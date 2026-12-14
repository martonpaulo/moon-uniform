#!/usr/bin/env node
// @ts-check
/*
 * The shared site library command (#448, #449): a product site keeps only its content in
 * `site-source/` and this writes every page, the shared stylesheet and script, and the accent
 * tokens into `site/`. Node built-ins only, like the owner page's command.
 *
 *   site-source/site.json            the content: product, theme, navigation, pages and sections
 *   site-source/fragments/*.html     trusted HTML the sections name: a demo, glyphs, figures, a body
 *   site/                            the output, committed and served as static files
 *   site/.site-library.json          the Skill Deck revision and the SHA-256 of every file written
 *
 * The sources live outside site/ because validate-site.sh treats every .html under site/ as a page.
 *
 * Commands (exit 0 ok, 1 invalid content or drift, 2 usage error), run from the repository root:
 *   build [--source DIR] [--out DIR]           write site/ from site-source/
 *   build --check [--source DIR] [--out DIR]   render in memory and name every file that differs
 *                                              (a page that differs only in whitespace matches)
 *
 * With a `product.json` (--product, default ./product.json), build also writes the kit's template pages
 * (#2725) from assets/site/strings.json, and refuses a site.json page at a kit path.
 *   build --output offline --out DIR [--site DIR]
 *       write only the pages an app shows offline, the sign-in result pages, each one self-contained:
 *       stylesheets and icon inlined (the icon read from --site, default site), no script, and every
 *       site link absolute, so the page loads nothing (url-standard.md section 8). --check compares them.
 *   build --output tablet --out DIR [--site DIR]
 *       the sign-in result pages a tablet plugin serves, made as --output offline makes them, in the light
 *       theme only: an e-ink screen has no dark appearance to follow. The page keeps width=device-width,
 *       so it takes the plugin's width (url-standard.md section 8).
 *   build --releases FILE
 *       also write the release-notes pages from FILE, the releases.json render-release-notes.sh writes at
 *       deploy (#2723); with --output offline, the update pages join the offline output.
 */
import { execFileSync } from "node:child_process";
import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { parseArgs } from "node:util";

const ASSETS = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..", "assets", "site");
/** Library files copied byte-identical into every site. */
const LIBRARY = ["styles/main.css", "scripts/main.js"];
const MANIFEST = ".site-library.json";
const EXIT = { ok: 0, data: 1, usage: 2 };

/**
 * The appearance control (#420) and the inline script that applies a stored choice before the
 * first paint. The script also marks the page as scripted, for the scroll-in motion. localStorage
 * can throw (blocked storage), so it is read inside try/catch; scripts/main.js does the rest.
 */
const PRE_PAINT =
  '(function () { var root = document.documentElement; root.classList.add("js"); try { var theme = localStorage.getItem("theme"); ' +
  'if (theme === "light" || theme === "dark") { root.setAttribute("data-theme", theme); ' +
  'var scheme = document.querySelector(\'meta[name="color-scheme"]\'); if (scheme) scheme.setAttribute("content", theme); } } catch (error) {} })();';
/** The light-only page keeps the scripted mark and nothing of the appearance choice (workbench#2238). */
const PRE_PAINT_LIGHT = '(function () { document.documentElement.classList.add("js"); })();';
const THEME_SWITCH = `<div class="theme-switch" role="radiogroup" aria-label="Appearance" data-theme-switch hidden>
  <label><input type="radio" name="site-theme" value="system" checked><span>System</span></label>
  <label><input type="radio" name="site-theme" value="light"><span>Light</span></label>
  <label><input type="radio" name="site-theme" value="dark"><span>Dark</span></label>
</div>`;
/** The two rules around the dark block that main.css keeps for an explicit choice. */
const CHOICE_RULES = /\/\* Form controls and scrollbars follow an explicit choice too\. \*\/\s*:root\[data-theme="light"\] \{[^{}]*\}\s*:root\[data-theme="dark"\] \{[^{}]*\}\s*/;
/** The comment that explains the dark block, which goes with it. */
const APPEARANCE_NOTE = /\/\* Appearance \(#420\)[\s\S]*?\*\/\s*/;
/** The one place the library's dark palette is written: main.css, under the system preference. */
const DARK_BLOCK = /@media \(prefers-color-scheme: dark\) \{\s*:root:not\(\[data-theme="light"\]\) \{([^{}]*)\}\s*\}/;

class DataError extends Error {}

const read = (/** @type {string} */ file) => fs.readFileSync(file, "utf8");
const sha256 = (/** @type {string | Buffer} */ data) => crypto.createHash("sha256").update(data).digest("hex");

// --- Validation: a small JSON Schema subset, so site.schema.json is the one description --------

/**
 * @param {any} value
 * @param {any} schema
 * @param {string} where
 * @param {any} root
 */
function check(value, schema, where, root) {
  if (schema.$ref) {
    const name = schema.$ref.replace("#/$defs/", "");
    return check(value, root.$defs[name], where, root);
  }
  if (schema.oneOf) {
    const type = value && typeof value === "object" ? value.type : undefined;
    const match = schema.oneOf.find((/** @type {any} */ option) => {
      const target = option.$ref ? root.$defs[option.$ref.replace("#/$defs/", "")] : option;
      return target.properties?.type?.const === type;
    });
    if (!match) throw new DataError(`${where}: unknown section type ${JSON.stringify(type)}`);
    return check(value, match, where, root);
  }
  const kind = Array.isArray(value) ? "array" : value === null ? "null" : typeof value;
  const wanted = schema.type === "integer" ? "number" : schema.type;
  if (wanted && kind !== wanted) throw new DataError(`${where}: expected ${schema.type}, got ${kind}`);
  if (schema.const !== undefined && value !== schema.const) throw new DataError(`${where}: must be ${JSON.stringify(schema.const)}`);
  if (schema.enum && !schema.enum.includes(value)) throw new DataError(`${where}: must be one of ${schema.enum.join(", ")}`);
  if (typeof value === "string") {
    if (schema.minLength && value.length < schema.minLength) throw new DataError(`${where}: must not be empty`);
    if (schema.pattern && !new RegExp(schema.pattern).test(value)) throw new DataError(`${where}: does not match ${schema.pattern}`);
  }
  if (kind === "array") {
    if (schema.minItems && value.length < schema.minItems) throw new DataError(`${where}: needs at least ${schema.minItems} item(s)`);
    value.forEach((/** @type {any} */ item, /** @type {number} */ i) => check(item, schema.items, `${where}[${i}]`, root));
  }
  if (kind === "object" && schema.properties) {
    for (const key of schema.required || []) {
      if (!(key in value)) throw new DataError(`${where}.${key}: is required`);
    }
    for (const [key, needed] of Object.entries(schema.dependentRequired || {})) {
      if (!(key in value)) continue;
      for (const other of /** @type {string[]} */ (needed)) {
        if (!(other in value)) throw new DataError(`${where}.${other}: is required with ${key}`);
      }
    }
    for (const [key, item] of Object.entries(value)) {
      const sub = schema.properties[key];
      if (!sub) {
        if (schema.additionalProperties === false) throw new DataError(`${where}.${key}: is not a known field`);
        continue;
      }
      check(item, sub, `${where}.${key}`, root);
    }
  }
  if (kind === "object" && schema.additionalProperties && typeof schema.additionalProperties === "object") {
    for (const [key, item] of Object.entries(value)) check(item, schema.additionalProperties, `${where}.${key}`, root);
  }
}

// --- Rendering ------------------------------------------------------------------------------

/** Text from site.json is escaped; fragments and fields named `html` are trusted and are not. */
const esc = (/** @type {unknown} */ text) =>
  String(text).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

const isExternal = (/** @type {string} */ href) => /^https?:\/\//.test(href);
/** Every link that leaves the site opens a new tab, as validate-site.sh requires. */
const link = (/** @type {{href: string, label: string}} */ item, extra = "") =>
  isExternal(item.href)
    ? `<a target="_blank"${extra} href="${esc(item.href)}" rel="noopener">${esc(item.label)}</a>`
    : `<a href="${esc(item.href)}"${extra}>${esc(item.label)}</a>`;

/**
 * What follows a data-copy command's <code>: the copy icon that turns into "Copied!", and the live
 * status main.js writes, so a screen reader hears the copy too (#2161).
 */
const COMMAND_TAIL =
  '<span class="command-action" aria-hidden="true"><span class="command-icon"></span><span class="command-done">Copied!</span></span>' +
  '<span class="visually-hidden" aria-live="polite"></span>';

/**
 * A command's escaped text with a break opportunity after each separator inside a word (`/`, `.`, `-`, `@`),
 * so a narrow screen wraps a package name there and never inside a word (#2189); an option such as
 * `--save-dev` stays whole.
 * main.js copies the code's textContent, which a <wbr> does not change.
 * @param {string} text
 */
export const breakAtSeparators = (text) => esc(text).split(" ").map((word) =>
  word.startsWith("-") ? word : word.replace(/(?<=[A-Za-z0-9])([/.@-])(?=[A-Za-z0-9])/g, "$1<wbr>")).join(" ");

const NEW_TAB = '<span class="visually-hidden"> (opens in a new tab)</span>';
const OPENS = /opens in a new tab/i;
/**
 * Every link that opens a new tab says so in its name (interface standard rule 2, #2161), project
 * fragments and html fields included; the visible arrow stays main.css's ::after. An `aria-label`
 * replaces the link's text as its name, so a labelled link says it there instead (#2189).
 * @param {string} html
 */
export function nameNewTabs(html) {
  return html.replace(/(<a\b[^>]*\btarget=["']?_blank\b[^>]*>)([\s\S]*?)<\/a>/g, (whole, open, inner) => {
    if (OPENS.test(open) || OPENS.test(inner)) return whole;
    const labelled = open.replace(/(\baria-label=)(["'])([\s\S]*?)\2/, (_, name, quote, label) =>
      `${name}${quote}${label} (opens in a new tab)${quote}`);
    return labelled !== open ? `${labelled}${inner}</a>` : `${open}${inner}${NEW_TAB}</a>`;
  });
}

/** The address of a product site, from its host. */
const siteBase = (/** @type {string} */ host) => `https://${host}`;

/** The URL path a page file is served at: help/index.html is /help/, privacy.html is /privacy.html. */
const urlPath = (/** @type {string} */ file) => "/" + file.replace(/(^|\/)index\.html$/, "$1");

/**
 * @param {any} site
 * @param {(name: string, where: string) => string} fragment
 */
function renderer(site, fragment) {
  const p = site.product;
  const lightOnly = site.theme.mode === "light";
  const base = siteBase(p.host);
  const ind = (/** @type {string} */ text, /** @type {number} */ n) =>
    text.split("\n").map((line) => (line ? " ".repeat(n) + line : line)).join("\n");

  /** A product with no version and no downloadUrl has no release yet (#2113): no button, no version. */
  const released = "version" in p;
  const downloadButton = () =>
    `<a target="_blank" class="button primary" href="${esc(p.downloadUrl)}" rel="noopener">Download ${esc(p.name)} <span data-site-version>${esc(p.version)}</span></a>`;
  const unreleased = () => `<p>${esc(p.name)} has no release yet.</p>`;
  const brewCommand = () =>
    p.brew
      ? `<p class="command" data-copy><span class="command-prompt" aria-hidden="true">$</span><code>${breakAtSeparators(p.brew)}</code>${COMMAND_TAIL}</p>`
      : "";
  const heading = (/** @type {any} */ s, /** @type {string} */ id, level = 2) =>
    [s.eyebrow ? `<p class="eyebrow">${esc(s.eyebrow)}</p>` : "", `<h${level} id="${id}">${esc(s.title)}</h${level}>`]
      .filter(Boolean)
      .join("\n");
  const lead = (/** @type {any} */ s) => (s.lead ? `\n<p>${esc(s.lead)}</p>` : "");
  const sectionOpen = (/** @type {any} */ s, /** @type {string} */ classes, /** @type {string} */ titleId) => {
    const all = [classes, s.class].filter(Boolean).join(" ");
    return `<section class="${all}"${s.id ? ` id="${esc(s.id)}"` : ""} aria-labelledby="${titleId}">`;
  };

  /** @type {Record<string, (s: any, where: string, page: any) => string>} */
  const sections = {
    hero(s, where) {
      const demo = s.demo
        ? `\n<div class="demo" id="demo" role="region" aria-label="${esc(s.demoLabel || `Interactive ${p.name} demo`)}">\n${ind(fragment(s.demo, `${where}.demo`), 2)}\n</div>`
        : "";
      const copy = [
        `<img class="hero-icon" src="${esc(p.icon)}" width="128" height="128" alt="${esc(p.name)} application icon">`,
        heading(s, "hero-title", 1),
        `<p class="hero-summary">${esc(s.summary)}</p>`,
        released ? `<div class="actions">\n  ${downloadButton()}\n</div>` : unreleased(),
        p.brew ? `<p class="hero-or">or</p>\n${brewCommand()}` : "",
        s.stats ? `<p class="hero-stats" id="hero-stats" hidden></p>` : "",
      ].filter(Boolean);
      return `<section class="hero" id="top" aria-labelledby="hero-title">\n  <div class="hero-copy">\n${ind(copy.join("\n"), 4)}\n  </div>${ind(demo, 2)}\n</section>`;
    },
    "page-hero"(s, _where, page) {
      const crumbs = page.path === "index.html" || (page.noindex && !page.trail) ? "" : breadcrumbNav(page) + "\n";
      const id = `${s.id || "page"}-title`;
      return `<section class="page-hero" aria-labelledby="${id}">\n${ind(crumbs + heading(s, id, 1) + (s.summary ? `\n<p class="hero-summary">${esc(s.summary)}</p>` : ""), 2)}\n</section>`;
    },
    steps(s, where) {
      const id = `${s.id || "steps"}-title`;
      const items = s.items.map((/** @type {any} */ item) => {
        const keys = (item.keys || [])
          .map((/** @type {any} */ k) => `<kbd class="keycap${k.held ? " is-held" : ""}">${esc(k.text)}</kbd>`)
          .join("");
        return `<li class="card reveal">\n${keys ? `  <div class="keycap-row" aria-hidden="true">${keys}</div>\n` : ""}  <h3>${esc(item.title)}</h3>\n  <p>${esc(item.text)}</p>\n</li>`;
      });
      return `${sectionOpen(s, "section reveal", id)}\n${ind(heading(s, id) + lead(s), 2)}\n  <!-- role="list": WebKit drops list semantics from a list styled without markers. -->\n  <ol class="gesture grid grid-3 stack-on-tablet" role="list">\n${ind(items.join("\n"), 4)}\n  </ol>\n</section>`;
    },
    screenshots(s, where) {
      const id = `${s.id || "screenshots"}-title`;
      const figures = s.figures.map((/** @type {string} */ name, /** @type {number} */ i) => fragment(name, `${where}.figures[${i}]`));
      return `${sectionOpen(s, "section reveal", id)}\n${ind(heading(s, id) + lead(s), 2)}\n  <div class="screens">\n${ind(figures.join("\n"), 4)}\n  </div>\n</section>`;
    },
    features(s, where) {
      const id = `${s.id || "features"}-title`;
      const cards = s.cards.map((/** @type {any} */ card, /** @type {number} */ i) => {
        const at = `${where}.cards[${i}]`;
        const parts = [
          card.glyph ? `<span class="glyph-tile" aria-hidden="true">${fragment(card.glyph, `${at}.glyph`).trim()}</span>` : "",
          `<h3>${esc(card.title)}</h3>`,
          `<p>${esc(card.text)}</p>`,
          card.visual ? fragment(card.visual, `${at}.visual`).trim() : "",
        ].filter(Boolean);
        return `<article class="card feature${card.wide ? " span-2" : ""} reveal">\n${ind(parts.join("\n"), 2)}\n</article>`;
      });
      return `${sectionOpen(s, "features section", id)}\n${ind(heading(s, id) + lead(s), 2)}\n  <div class="grid grid-3 bento">\n${ind(cards.join("\n"), 4)}\n  </div>\n</section>`;
    },
    showcase(s, where) {
      const id = `${s.id || "showcase"}-title`;
      const copy = `<div class="showcase-copy reveal">\n${ind(heading(s, id) + `\n<p>${esc(s.text)}</p>`, 2)}\n</div>`;
      return `${sectionOpen(s, "showcase figure-first section", id)}\n${ind(fragment(s.figure, `${where}.figure`).trim(), 2)}\n${ind(copy, 2)}\n</section>`;
    },
    download(s) {
      const id = `${s.id || "download"}-title`;
      const parts = [
        `<img src="${esc(p.icon)}" alt="" width="96" height="96" loading="lazy">`,
        `<p class="eyebrow">${esc(s.eyebrow || (released ? "Latest stable release" : "Download"))}</p>`,
        `<h2 id="${id}">${esc(p.name)}${released ? ` <span data-site-version>${esc(p.version)}</span>` : ""}</h2>`,
        `<p>${esc(s.text)}</p>`,
        released
          ? `<div class="actions">\n  ${downloadButton()}${s.releaseNotes ? `\n  <a class="button secondary" href="/release-notes/${esc(p.version)}/">Release notes</a>` : ""}\n</div>`
          : unreleased(),
        p.brew ? `<p class="command-label">Or with ${p.brewUrl ? `<a target="_blank" href="${esc(p.brewUrl)}" rel="noopener">Homebrew</a>` : "Homebrew"}:</p>\n${brewCommand()}` : "",
        s.note ? `<p class="command-note">${esc(s.note)}</p>` : "",
        s.noteHtml ? `<p class="command-note">${s.noteHtml}</p>` : "",
        s.count ? `<p class="download-count" id="download-count" hidden></p>` : "",
        s.help ? `<a class="text-link" href="${esc(s.help.href)}">${esc(s.help.label)}</a>` : "",
      ].filter(Boolean);
      return `${sectionOpen({ ...s, id: s.id || "download" }, "download section reveal", id)}\n${ind(parts.join("\n"), 2)}\n</section>`;
    },
    links(s) {
      const id = `${s.id || "links"}-title`;
      const cards = s.cards.map(
        (/** @type {any} */ c) =>
          `<a class="card card-link" href="${esc(c.href)}">\n  <h3>${esc(c.title)}</h3>\n  <p>${esc(c.text)}</p>\n  <span class="card-link-label">${esc(c.label)}</span>\n</a>`,
      );
      return `${sectionOpen(s, "section reveal", id)}\n${ind(heading(s, id), 2)}\n  <div class="grid grid-2">\n${ind(cards.join("\n"), 4)}\n  </div>\n</section>`;
    },
    prose(s) {
      const id = `${s.id || "prose"}-title`;
      const paragraphs = s.paragraphs.map((/** @type {any} */ para) => `<p>${para.html ?? esc(para.text)}</p>`);
      return `${sectionOpen(s, "section reveal", id)}\n${ind(heading(s, id) + "\n" + paragraphs.join("\n"), 2)}\n</section>`;
    },
    fragment(s, where) {
      return fragment(s.name, `${where}.name`).trimEnd();
    },
    /** A template page of the kit (#2725): icon, code, what happened, what to do next, home. */
    result(s) {
      const parts = [
        `<img src="${esc(p.icon)}" width="64" height="64" alt="">`,
        s.code ? `<p class="eyebrow">${esc(s.code)}</p>` : "",
        `<h1 id="result-title">${esc(s.title)}</h1>`,
        `<p class="hero-summary">${esc(s.detail)}${s.saved ? ` ${esc(s.saved)}` : ""}</p>`,
        s.next ? `<p><strong>${esc(s.next.label)}:</strong> ${esc(s.next.text)}</p>` : "",
        s.privacy ? `<p><a class="text-link" href="${esc(s.privacy.href)}">${esc(s.privacy.label)}</a></p>` : "",
        s.home ? `<div class="actions">\n  <a class="button primary" href="/">${esc(s.home)}</a>\n</div>` : "",
      ].filter(Boolean);
      return `<section class="page-hero" aria-labelledby="result-title">\n${ind(parts.join("\n"), 2)}\n</section>`;
    },
    /** One release's notes (#2725): date and Latest badge, its title (a link on the list), the notes, a download or a way back. */
    notes(s) {
      const id = `title-${s.version}`;
      const time = s.date ? `<time datetime="${esc(s.date)}">${esc(s.dateText)}</time>` : "";
      const badge = s.latest ? ` <span class="pill">${esc(s.latest)}</span>` : "";
      const level = s.level || 2;
      const title = s.href ? `<a href="${esc(s.href)}">${esc(s.title)}</a>` : esc(s.title);
      const parts = [
        s.title && (time || badge) ? `<p class="eyebrow">${time}${badge}</p>` : "",
        s.title ? `<h${level} id="${id}">${title}</h${level}>` : "",
        !s.title && time ? `<p>${esc(s.released)} ${time}.</p>` : "",
        s.html,
        s.download && released ? `<div class="actions">\n  ${downloadButton()}\n</div>` : "",
        s.back ? `<p><a class="text-link" href="/release-notes/">${esc(s.back)}</a></p>` : "",
      ].filter(Boolean);
      const name = s.title ? `aria-labelledby="${id}"` : `aria-label="${esc(s.label)}"`;
      return `<section class="section" id="${esc(s.id)}" ${name}>\n${ind(parts.join("\n"), 2)}\n</section>`;
    },
  };

  /** @param {any} page */
  function crumbs(page) {
    return [{ label: p.name, href: "/" }, ...(page.trail || []), { label: page.crumb || page.title }];
  }

  /** @param {any} page */
  function breadcrumbNav(page) {
    const items = crumbs(page).map((c, i, all) =>
      i === all.length - 1 ? `<li aria-current="page">${esc(c.label)}</li>` : `<li><a href="${esc(c.href)}">${esc(c.label)}</a></li>`,
    );
    return `<nav class="breadcrumb" aria-label="Breadcrumb">\n  <ol>\n${ind(items.join("\n"), 4)}\n  </ol>\n</nav>`;
  }

  /** @param {any} page */
  function jsonLd(page) {
    const url = base + urlPath(page.path);
    if (page.path === "index.html") {
      const app = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        name: p.name,
        applicationCategory: p.category,
        operatingSystem: p.operatingSystem,
        url,
        ...(released ? { downloadUrl: p.downloadUrl, softwareVersion: p.version } : {}),
        description: page.description,
        license: p.license.url,
        isAccessibleForFree: true,
        offers: { "@type": "Offer", price: "0", priceCurrency: "USD" },
        author: { "@type": "Person", "@id": p.author.id, name: p.author.name, url: p.author.url },
        ...(p.socialCard ? { image: base + p.socialCard.path } : {}),
        ...(p.screenshots ? { screenshot: p.screenshots.map((/** @type {string} */ s) => base + s) } : {}),
      };
      const web = { "@context": "https://schema.org", "@type": "WebSite", name: p.name, url };
      return [JSON.stringify(app, null, 2), JSON.stringify(web)];
    }
    if (page.noindex && !page.trail) return [];
    const list = {
      "@context": "https://schema.org",
      "@type": "BreadcrumbList",
      itemListElement: crumbs(page).map((c, i) => ({
        "@type": "ListItem",
        position: i + 1,
        name: c.label,
        item: c.href ? base + c.href : url,
      })),
    };
    return [JSON.stringify(list)];
  }

  /** @param {any} page */
  function head(page) {
    const url = base + urlPath(page.path);
    const t = esc(page.title);
    const d = esc(page.description);
    const lines = [
      `<meta charset="utf-8">`,
      `<meta name="viewport" content="width=device-width, initial-scale=1">`,
      `<meta name="color-scheme" content="${lightOnly ? "light" : "light dark"}">`,
      `<title>${t}</title>`,
      `<meta name="description" content="${d}">`,
      page.noindex ? `<meta name="robots" content="noindex">` : `<link rel="canonical" href="${esc(url)}">`,
      ...(lightOnly
        ? [`<meta name="theme-color" content="${esc(site.theme.background.light)}">`]
        : [
            `<meta name="theme-color" content="${esc(site.theme.background.dark)}" media="(prefers-color-scheme: dark)">`,
            `<meta name="theme-color" content="${esc(site.theme.background.light)}" media="(prefers-color-scheme: light)">`,
          ]),
      ...(site.icons || []).map((/** @type {any} */ i) =>
        `<link rel="${esc(i.rel)}"${i.type ? ` type="${esc(i.type)}"` : ""} href="${esc(i.href)}"${i.sizes ? ` sizes="${esc(i.sizes)}"` : ""}>`,
      ),
    ];
    if (!page.noindex) {
      lines.push(
        `<meta property="og:type" content="${esc(page.ogType || "website")}">`,
        `<meta property="og:site_name" content="${esc(p.name)}">`,
        `<meta property="og:title" content="${t}">`,
        `<meta property="og:description" content="${d}">`,
        `<meta property="og:url" content="${esc(url)}">`,
      );
      if (p.socialCard) {
        lines.push(
          `<meta property="og:image" content="${esc(base + p.socialCard.path)}">`,
          `<meta property="og:image:type" content="image/jpeg">`,
          `<meta property="og:image:width" content="1200">`,
          `<meta property="og:image:height" content="630">`,
          `<meta property="og:image:alt" content="${esc(p.socialCard.alt)}">`,
          `<meta name="twitter:card" content="summary_large_image">`,
          `<meta name="twitter:title" content="${t}">`,
          `<meta name="twitter:description" content="${d}">`,
          `<meta name="twitter:image" content="${esc(base + p.socialCard.path)}">`,
        );
      }
    } else {
      lines.push(`<meta property="og:site_name" content="${esc(p.name)}">`);
    }
    lines.push(
      `<!-- Before the first paint and the stylesheets: the scroll-in motion hides sections only when`,
      `     this ran, and a stored appearance choice applies without a flash (#420). -->`,
      `<script>${lightOnly ? PRE_PAINT_LIGHT : PRE_PAINT}</script>`,
    );
    for (const sheet of ["/styles/main.css", "/styles/accent.css", ...(site.styles || [])]) {
      lines.push(`<link rel="stylesheet" href="${esc(sheet)}">`);
    }
    for (const script of ["/scripts/main.js", ...((page.path === "index.html" ? site.homeScripts : []) || [])]) {
      lines.push(`<script src="${esc(script)}" defer></script>`);
    }
    for (const block of jsonLd(page)) {
      lines.push(`<script type="application/ld+json">\n${block}\n</script>`);
    }
    return lines.join("\n");
  }

  /** @param {any} page */
  function header(page) {
    const here = urlPath(page.path);
    const onHome = page.path === "index.html";
    const nav = site.nav.map((/** @type {any} */ item) => {
      // Section anchors are relative on the home page and absolute elsewhere.
      const href = item.href.startsWith("#") && !onHome ? "/" + item.href : item.href;
      return link({ href, label: item.label }, href === here ? ` aria-current="page"` : "");
    });
    return `<header class="site-header" aria-label="Primary navigation">
  <div class="site-header-inner">
    <a class="brand" href="/" aria-label="${esc(p.name)} home">
      <img src="${esc(p.icon)}" width="36" height="36" alt="">
      <span>${esc(p.name)}</span>
    </a>
    <nav aria-label="Page sections">
${ind(nav.join("\n"), 6)}
    </nav>
${lightOnly ? "" : ind(THEME_SWITCH, 4) + "\n"}  </div>
</header>`;
  }

  function footer() {
    const links = site.footer.links.map((/** @type {any} */ item) => link(item));
    return `<footer class="site-footer">
  <div class="site-footer-inner">
    <p>${site.footer.html}</p>
    <nav aria-label="Site links">
${ind(links.join("\n"), 6)}
    </nav>
  </div>
</footer>`;
  }

  /** @param {any} page @param {number} index */
  return function page(page, index) {
    const where = `pages[${index}]`;
    const body = page.sections.map((/** @type {any} */ s, /** @type {number} */ i) => sections[s.type](s, `${where}.sections[${i}]`, page));
    return nameNewTabs(`<!doctype html>
<html lang="${esc(p.language || "en")}">
<head>
${ind(head(page), 2)}
</head>
<body${page.bodyClass ? ` class="${esc(page.bodyClass)}"` : ""}>
  <a class="skip-link" href="#main">Skip to content</a>
${page.bare ? "" : ind(header(page), 2) + "\n"}
  <main id="main">
${ind(body.join("\n\n"), 4)}
  </main>
${page.bare ? "" : "\n" + ind(footer(), 2)}
</body>
</html>
`);
  };
}

/** A kit text page: a title with its summary, then one titled section per part, in the kit's order. */
const textPage = (/** @type {string} */ rel, /** @type {string} */ title, /** @type {string} */ brand,
  /** @type {string} */ summary, /** @type {{id: string, title: string, paragraphs: any[]}[]} */ parts) => ({
  path: rel, title: `${title} | ${brand}`, description: summary, crumb: title,
  sections: [{ type: "page-hero", title, summary }, ...parts.map((part) => ({ type: "prose", ...part }))],
});

/** @param {string} key @param {any} record @param {string} where */
function needText(record, key, where) {
  if (typeof record?.[key] !== "string" || !record[key].trim()) throw new DataError(`${where}.${key}: the kit page needs this text`);
  return record[key];
}

const PRIVACY = "product.json privacy";

/** The privacy page (url-standard.md section 8): fixed titles in their order, the product's data. @param {any} product @param {string} brand @param {any} strings */
function privacyPage(product, brand, strings) {
  const s = strings.privacyPage;
  const data = product.privacy;
  if (!data) throw new DataError("product.json: paths lists /privacy/ but privacy is missing");
  const summary = needText(data, "summary", PRIVACY) + (data.local ? ` ${s.deviceOnly}` : "");
  const contact = needText(data, "contact", PRIVACY);
  const services = (product.sign_in || []).map((/** @type {any} */ item) => item.service);
  const scopes = data.scopes || [];
  const signIn = services.map((/** @type {string} */ id) => {
    const lines = scopes.filter((/** @type {any} */ scope) => scope.service === id)
      .map((/** @type {any} */ scope) => `<code>${esc(scope.scope)}</code>: ${esc(scope.use)}`);
    if (!lines.length) throw new DataError(`product.json privacy.scopes: sign_in service ${id} lists no scope`);
    return { html: `<strong>${esc(strings.services[id] || id)}</strong>. ${lines.join("; ")}.` };
  });
  if (services.includes("google")) {
    const policy = "Google API Services User Data Policy";
    signIn.push({ html: esc(s.limitedUse.replaceAll("{product}", brand)).replace(policy,
      link({ href: s.limitedUsePolicy, label: policy })) });
  }
  const [year, month, day] = data.changed.split("-").map(Number);
  const changed = new Date(Date.UTC(year, month - 1, day))
    .toLocaleDateString("en-US", { year: "numeric", month: "long", day: "numeric", timeZone: "UTC" });
  const bug = product.report_bug ? ` ${link({ href: product.report_bug, label: strings.helpPage.bug })}.` : "";
  const texts = (/** @type {string[]} */ items, /** @type {string} */ none) => (items.length ? items : [none]).map((text) => ({ text }));
  return textPage("privacy/index.html", s.title, brand, summary, [
    { id: "collected", title: s.collected, paragraphs: texts(data.collected, s.nothingCollected) },
    { id: "kept", title: s.kept, paragraphs: [{ text: needText(data, "kept", PRIVACY) }] },
    { id: "shared", title: s.shared, paragraphs: texts(data.services, s.nobody) },
    { id: "sign-in", title: s.signIn, paragraphs: signIn.length ? signIn : [{ text: s.noSignIn }] },
    { id: "retention", title: s.retention, paragraphs: [{ text: needText(data, "retention", PRIVACY) }] },
    { id: "rights", title: s.rights, paragraphs: [{ text: needText(data, "rights", PRIVACY) }] },
    { id: "contact", title: s.contact, paragraphs: [{ html: `${esc(s.write)} <a href="mailto:${esc(contact)}">${esc(contact)}</a>.${bug}` }] },
    { id: "changed", title: s.changed, paragraphs: [{ text: `${changed}.` }] },
  ]);
}

/**
 * The help page (url-standard.md section 8) from site-source/help.json: `summary`, then `install`, `first_steps`
 * and `uninstall` (paragraphs), `shortcuts` ({keys, action}), `problems` and `faq` ({question, answer}); an empty
 * or absent list drops its section, and Report a bug closes the page.
 * @param {any} product @param {string} brand @param {any} help @param {any} s
 */
function helpPage(product, brand, help, s) {
  if (!help) throw new DataError("product.json: paths lists /help/ but site-source/help.json is missing");
  const where = "site-source/help.json";
  const report = needText(product, "report_bug", "product.json");
  const list = (/** @type {string} */ key) => {
    const value = help[key] ?? [];
    if (!Array.isArray(value)) throw new DataError(`${where}.${key}: must be a list`);
    return value;
  };
  const paragraphs = (/** @type {string} */ key) =>
    list(key).map((text, i) => ({ text: needText({ text }, "text", `${where}.${key}[${i}]`) }));
  const pairs = (/** @type {string} */ key, /** @type {string} */ a, /** @type {string} */ b, /** @type {string} */ tag) =>
    list(key).map((item, i) => ({
      html: `<${tag}>${esc(needText(item, a, `${where}.${key}[${i}]`))}</${tag}> ${esc(needText(item, b, `${where}.${key}[${i}]`))}`,
    }));
  const parts = [
    { id: "install", title: s.install, paragraphs: paragraphs("install") },
    { id: "first-steps", title: s.firstSteps, paragraphs: paragraphs("first_steps") },
    { id: "shortcuts", title: s.shortcuts, paragraphs: pairs("shortcuts", "keys", "action", "kbd") },
    { id: "problems", title: s.problems, paragraphs: pairs("problems", "question", "answer", "strong") },
    { id: "uninstall", title: s.uninstall, paragraphs: paragraphs("uninstall") },
    { id: "faq", title: s.faq, paragraphs: pairs("faq", "question", "answer", "strong") },
  ].filter((part) => part.paragraphs.length);
  parts.push({ id: "report-bug", title: s.bug, paragraphs: [{ html: link({ href: report, label: s.bugText }) }] });
  return textPage("help/index.html", s.title, brand, needText(help, "summary", where), parts);
}

/*
 * The changelog Markdown of one release (`release-notes.sh --json`'s `body`) as HTML: `### ` group headings,
 * `- ` bullets with indented continuation lines, `>` quotes, paragraphs, and inline code spans, **bold** and
 * https links. The same subset render-release-notes.sh renders (sparkle-release-notes.md), ported for the kit.
 */
const KEY_NAMES = ["Tab", "Esc", "Escape", "Return", "Enter", "Space", "Delete", "Backspace", "Home", "End", "Fn", "Shift",
  "Control", "Ctrl", "Option", "Opt", "Alt", "Command", "Cmd", "Up", "Down", "Left", "Right", "PageUp", "PageDown", "F[0-9]{1,2}"].join("|");
const KEY_SYMBOLS = "⌘⇧⌥⌃⎋⇥⏎⌫⌦↩←→↑↓⇪";
const KEY = `(?:[${KEY_SYMBOLS}]|${KEY_NAMES}|[A-Za-z0-9])`;
/** A key follows another after "+" or a space, or at once when it is a symbol or a name, or a letter or digit right after a symbol (⌘C). */
const KEY_CHORD = new RegExp(`^${KEY}(?:[+ ]${KEY}|(?:[${KEY_SYMBOLS}]|${KEY_NAMES})|(?<=[${KEY_SYMBOLS}])[A-Za-z0-9])*$`, "u");
const PUNCTUATION_KEY = new Set("`~!@#$%^&*()-_=+[]{}\\|;:'\",.<>/?");
/** An option such as --cask or --dry-run, kept whole by the library's `code .flag` style (#2309). */
const FLAG = /(?<![\w-])(--[a-z][a-z0-9]*(?:-[a-z0-9]+)*)/g;

/** One code span: keycaps for a key, a punctuation key or a chord, else a code chip with each option a flag span. @param {string} raw */
function codeHtml(raw) {
  if (PUNCTUATION_KEY.has(raw)) return `<kbd>${esc(raw)}</kbd>`;
  if (KEY_CHORD.test(raw) && (raw.length > 1 || !/^[A-Za-z0-9]$/.test(raw))) {
    return (raw.match(new RegExp(KEY, "gu")) || []).map((key) => `<kbd>${esc(key)}</kbd>`).join("");
  }
  return `<code>${esc(raw).replace(FLAG, '<span class="flag">$1</span>')}</code>`;
}

/** Text outside code spans: escaped, then **bold** and [label](https://…) links. @param {string} raw */
const plainHtml = (raw) => esc(raw).replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
  .replace(/\[([^\]]+)\]\((https:\/\/[^)\s"]+)\)/g, '<a target="_blank" href="$2" rel="noopener">$1</a>');

/**
 * CommonMark code spans: a run of N backticks opens a span only a run of exactly N closes, one space at each end
 * is stripped when the content is not all spaces, and an unclosed run stays literal.
 * @param {string} text
 */
export function inlineHtml(text) {
  let out = "";
  let pos = 0;
  const ticks = /`+/g;
  for (let open = ticks.exec(text); open; open = ticks.exec(text)) {
    const size = open[0].length;
    let close;
    for (let m = ticks.exec(text); m; m = ticks.exec(text)) if (m[0].length === size) { close = m; break; }
    if (!close) { ticks.lastIndex = open.index + size; continue; }
    let content = text.slice(open.index + size, close.index).replace(/\n/g, " ");
    if (content.length > 1 && content.startsWith(" ") && content.endsWith(" ") && content.trim()) content = content.slice(1, -1);
    out += plainHtml(text.slice(pos, open.index)) + codeHtml(content);
    pos = close.index + size;
  }
  return out + plainHtml(text.slice(pos));
}

/** The changelog's change-group heading. */
const GROUP = "### ";

/** @param {string} body @param {Record<string, string>} groups the change-group names the kit shows */
export function notesHtml(body, groups) {
  /** @type {[string, any][]} */
  const blocks = [];
  let paragraph = false;
  for (const line of body.split("\n")) {
    const last = blocks[blocks.length - 1];
    if (!line.trim()) paragraph = false;
    else if (line.startsWith(GROUP)) { blocks.push(["h3", line.slice(GROUP.length).trim()]); paragraph = false; }
    else if (line.startsWith(">")) {
      const text = line.slice(1).trim();
      if (last?.[0] === "quote") last[1] = `${last[1]} ${text}`.trim(); else blocks.push(["quote", text]);
      paragraph = false;
    } else if (line.startsWith("- ")) {
      if (last?.[0] !== "ul") blocks.push(["ul", [line.slice(2).trim()]]); else last[1].push(line.slice(2).trim());
      paragraph = false;
    } else if (line.startsWith("  ") && last?.[0] === "ul") last[1][last[1].length - 1] += " " + line.trim();
    else if (paragraph) last[1] += " " + line.trim();
    else { blocks.push(["p", line.trim()]); paragraph = true; }
  }
  return blocks.map(([kind, value]) => {
    if (kind === "h3") return `<h3 class="notes-type">${esc(groups[value] || value)}</h3>`;
    if (kind === "ul") return `<ul class="notes-list">\n${value.map((/** @type {string} */ item) => `  <li>${inlineHtml(item)}</li>`).join("\n")}\n</ul>`;
    if (kind === "quote") return `<blockquote class="notes-quote"><p>${inlineHtml(value)}</p></blockquote>`;
    return `<p>${inlineHtml(value)}</p>`;
  }).join("\n");
}

const RELEASES = "releases.json";

/**
 * The release-notes pages (url-standard.md section 8) from the releases JSON render-release-notes.sh writes at
 * deploy (#2723): the list, newest first with the newest marked Latest and its download, one page per version,
 * and with `/release-notes/<version>/update/` the update page Sparkle shows, with no header or footer.
 * Every page carries noindex, as the deploy writes them and the committed sitemap cannot list them, and the
 * list and version pages keep the breadcrumb (a `trail`) every inner site page needs.
 * @param {any[]} releases @param {Set<string>} paths @param {string} brand @param {any} strings
 */
function releasePages(releases, paths, brand, strings) {
  const s = strings.releaseNotes;
  if (!Array.isArray(releases)) throw new DataError(`${RELEASES}: must be a list of releases`);
  const fill = (/** @type {string} */ text, /** @type {string} */ version) => text.replaceAll("{product}", brand).replaceAll("{version}", version);
  const longDate = (/** @type {string} */ iso) => {
    const [year, month, day] = iso.split("-").map(Number);
    return `${day} ${new Date(Date.UTC(year, month - 1, day)).toLocaleDateString("en-US", { month: "long", year: "numeric", timeZone: "UTC" })}`;
  };
  const notes = releases.map((entry, i) => {
    const where = `${RELEASES}[${i}]`;
    const version = needText(entry, "version", where);
    if (!/^[0-9]+\.[0-9]+\.[0-9]+$/.test(version)) throw new DataError(`${where}.version: ${version} is not X.Y.Z`);
    const date = entry.date ? needText(entry, "date", where) : "";
    if (date && !/^[0-9]{4}-[0-9]{2}-[0-9]{2}$/.test(date)) throw new DataError(`${where}.date: ${date} is not YYYY-MM-DD`);
    return { type: "notes", id: `v${version}`, version, title: `${brand} ${version}`, date, dateText: date ? longDate(date) : "",
      html: notesHtml(needText(entry, "body", where), s.groups), latest: i === 0 ? s.latest : "" };
  });
  const pages = [{
    path: "release-notes/index.html", title: `${s.title} | ${brand}`, description: fill(s.summary, ""), noindex: true, crumb: s.title, trail: [],
    sections: [{ type: "page-hero", title: s.title, summary: fill(s.summary, "") }, ...notes.map((n) => ({ ...n, href: `/release-notes/${n.version}/`, download: !!n.latest }))],
  }];
  for (const n of notes) {
    const summary = fill(s.versionSummary, n.version);
    pages.push({
      path: `release-notes/${n.version}/index.html`, title: `${n.title} | ${brand}`, description: summary, noindex: true, crumb: n.version,
      trail: [{ label: s.title, href: "/release-notes/" }],
      sections: [{ type: "page-hero", title: n.title, summary }, { ...n, title: "", label: summary, released: s.released, back: s.all }],
    });
    if (paths.has("/release-notes/<version>/update/")) {
      const title = fill(s.update, n.version);
      pages.push({
        path: `release-notes/${n.version}/update/index.html`, title: `${title} | ${brand}`, description: summary, noindex: true, crumb: title,
        bare: true, bodyClass: "notes-page is-update", sections: [{ ...n, title, level: 1, latest: "" }],
      });
    }
  }
  return pages;
}

/**
 * The kit's template pages (url-standard.md section 8, #2725) for the paths `product.json` lists: 404, 410
 * and one sign-in result page per service and state, `callback/<service>/<state>.html`, which the
 * product's server or forwarding page serves with its status. Every fixed text comes from strings.json.
 * With `/privacy/` and `/help/` it also writes those two pages, from `product.json` and `help` (site-source/help.json),
 * and with `/release-notes/` and `releases` (the deploy's releases.json) the release-notes pages.
 * @param {any} product @param {string} brand @param {any} [help] @param {any} [releases]
 */
export function kitPages(product, brand, help, releases) {
  if (!product) return [];
  const strings = JSON.parse(read(path.join(ASSETS, "strings.json")));
  const paths = new Set(product.paths || []);
  const page = (/** @type {string} */ rel, /** @type {any} */ s) => ({
    path: rel, title: `${s.title} | ${brand}`, description: s.detail, noindex: true, crumb: s.title, sections: [{ type: "result", ...s }],
  });
  const pages = [];
  if (paths.has("/404.html")) {  // 404 and 410 are one kind: a site answers both (url-standard.md section 6)
    pages.push(page("404.html", { ...strings.notFound, home: strings.home }), page("410.html", { ...strings.removed, home: strings.home }));
  }
  const services = (product.sign_in || []).map((/** @type {any} */ item) => item.service);
  if (services.length && !(paths.has("/callback/<service>/") && paths.has("/privacy/"))) {
    throw new DataError("product.json: sign_in lists a service but paths lacks /callback/<service>/ or /privacy/");
  }
  if (paths.has("/privacy/")) pages.push(privacyPage(product, brand, strings));
  if (paths.has("/help/")) pages.push(helpPage(product, brand, help, strings.helpPage));
  if (releases !== undefined) {
    if (!paths.has("/release-notes/")) throw new DataError(`product.json: --releases names ${RELEASES} but paths lacks /release-notes/`);
    pages.push(...releasePages(releases, paths, brand, strings));
  }
  for (const id of services) {
    const name = strings.services[id];
    if (!name) throw new DataError(`product.json: sign_in service ${id} has no display name in strings.json`);
    for (const state of strings.signIn) {
      const fill = (/** @type {string} */ text) => text.replaceAll("{service}", name);
      pages.push(page(`callback/${id}/${state.id}.html`, {
        title: fill(state.title), detail: fill(state.detail), saved: state.saved ? strings.nothingSaved : "",
        next: { label: strings.next, text: state.next }, privacy: { href: "/privacy/", label: strings.privacy },
      }));
    }
  }
  return pages;
}

/**
 * The library's dark palette, read from main.css's one dark block.
 * @param {string} css
 * @returns {Record<string, string>}
 */
export function libraryDarkTokens(css) {
  const block = DARK_BLOCK.exec(css);
  if (!block) throw new Error("main.css has no dark palette block under :root:not([data-theme=\"light\"])");
  /** @type {Record<string, string>} */
  const tokens = {};
  for (const [, name, value] of block[1].matchAll(/--([\w-]+):\s*([^;]+);/g)) tokens[name] = value.trim();
  return tokens;
}

/**
 * The library's stylesheet for a light-only site: one light scheme, the dark block and the rules
 * for an explicit choice removed, so a dark system still sees the light page (workbench#2238).
 * @param {string} css
 */
export function lightLibraryCss(css) {
  if (!DARK_BLOCK.test(css) || !CHOICE_RULES.test(css) || !css.includes("color-scheme: light dark;")) {
    throw new Error("main.css no longer has the dark block, the choice rules or the light dark scheme this build removes");
  }
  if (!SWITCH_NOTE.test(css) || !css.includes(".theme-switch")) throw new Error("main.css no longer has the appearance control rules this build removes");
  return css.replace(APPEARANCE_NOTE, "").replace(DARK_BLOCK, "").replace(CHOICE_RULES, "").replace(SWITCH_NOTE, "").replace(SWITCH_RULES, "")
    .replace("color-scheme: light dark;", "color-scheme: light;");
}

/** The appearance module of main.js, from its comment to the end of the control's wiring. */
const APPEARANCE_JS = /\/\/ Appearance \(#420\)[\s\S]*?\n  themeSwitch\.hidden = false;\n\}\n\n/;
/** The appearance control's comment and rules in main.css. */
const SWITCH_NOTE = /\/\* The appearance control \(#420\)[\s\S]*?\*\/\s*/;
const SWITCH_RULES = /\.theme-switch[^{}]*\{[^{}]*\}\s*/g;

/**
 * The library's script for a light-only site: the appearance module removed (workbench#2243).
 * @param {string} js
 */
export function lightLibraryJs(js) {
  if (!APPEARANCE_JS.test(js)) throw new Error("main.js no longer has the appearance module this build removes");
  return js.replace(APPEARANCE_JS, "");
}

const NAMED = /** @type {Record<string, string>} */ ({ white: "#ffffff", black: "#000000" });
/** The WCAG 2 relative-luminance and contrast constants, and the 1.4.11 non-text minimum. */
const WCAG = Object.freeze({
  channelMax: 255, linearKnee: 0.04045, linearSlope: 12.92, gammaOffset: 0.055, gammaScale: 1.055, gamma: 2.4,
  weights: [0.2126, 0.7152, 0.0722], flare: 0.05, nonText: 3,
});
/** Where each channel's two hex digits start in a six-digit colour. */
const HEX_CHANNELS = [0, 2, 4];
const HEX_DIGITS = 2;
/** @param {string} value @returns {number[] | null} sRGB 0..255, or null for anything but hex or white/black */
function rgb(value) {
  const hex = (NAMED[value.trim().toLowerCase()] || value.trim()).replace(/^#/, "");
  if (/^[0-9a-f]{3}$/i.test(hex)) return [...hex].map((c) => parseInt(c + c, 16));
  if (/^[0-9a-f]{6}$/i.test(hex)) return HEX_CHANNELS.map((i) => parseInt(hex.slice(i, i + HEX_DIGITS), 16));
  return null;
}
/** @param {number[]} c */
const luminance = (c) => c
  .map((v) => {
    const s = v / WCAG.channelMax;
    return s <= WCAG.linearKnee ? s / WCAG.linearSlope : ((s + WCAG.gammaOffset) / WCAG.gammaScale) ** WCAG.gamma;
  })
  .reduce((sum, v, i) => sum + v * WCAG.weights[i], 0);
/** WCAG contrast ratio of two sRGB colours. @param {number[]} a @param {number[]} b */
export const contrast = (a, b) => {
  const [hi, lo] = [luminance(a), luminance(b)].sort((x, y) => y - x);
  return (hi + WCAG.flare) / (lo + WCAG.flare);
};

/**
 * The focus ring's colour for one accent, from main.css's --focus-ring: the accent itself or a
 * color-mix in srgb of the accent with a hex, white or black.
 * shortcut: hex colours only; a site whose accent is another CSS colour is not checked, upgrade to a
 * CSS colour parser when one appears.
 * @param {string} ring @param {string} accent @returns {number[] | null}
 */
export function focusRingColour(ring, accent) {
  const base = rgb(accent);
  if (!base) return null;
  if (ring.trim() === "var(--accent)") return base;
  const mix = /^color-mix\(in srgb, var\(--accent\) (\d+(?:\.\d+)?)%, ([^)]+)\)$/.exec(ring.trim());
  if (!mix) throw new Error(`main.css --focus-ring is neither var(--accent) nor a color-mix site.mjs can check: ${ring}`);
  const other = rgb(mix[2]);
  if (!other) throw new Error(`main.css --focus-ring mixes with a colour site.mjs cannot read: ${mix[2]}`);
  const share = Number(mix[1]) / 100;
  return base.map((v, i) => v * share + other[i] * (1 - share));
}

/**
 * Every focus ring under 3:1 (WCAG 1.4.11) against the surfaces it is drawn on: the page
 * background and white in light mode, the dark background and strong surface in dark mode.
 * @param {string} css main.css @param {any} theme site.theme @param {boolean} lightOnly
 * @returns {string[]}
 */
export function focusRingProblems(css, theme, lightOnly) {
  const ring = /--focus-ring:\s*([^;]+);/.exec(css);
  if (!ring) throw new Error("main.css has no --focus-ring");
  /** @type {Record<string, string>} every token of the top-level :root blocks, in order */
  const lightTokens = {};
  for (const [, body] of css.replace(/\/\*[\s\S]*?\*\//g, "").matchAll(/^:root \{([^{}]*)\}/gm)) {
    for (const [, name, value] of body.matchAll(/--([\w-]+):\s*([^;]+);/g)) lightTokens[name] = value.trim();
  }
  const schemes = [["light", { ...lightTokens, ...theme.accent.light }, ["bg", "surface-strong"]]];
  if (!lightOnly) schemes.push(["dark", { ...lightTokens, ...libraryDarkTokens(css), ...theme.accent.light, ...theme.accent.dark }, ["bg", "surface-strong"]]);
  const problems = [];
  for (const [scheme, tokens, surfaces] of /** @type {[string, Record<string, string>, string[]][]} */ (schemes)) {
    const colour = focusRingColour(ring[1], tokens.accent || "");
    if (!colour) continue;
    for (const surface of surfaces) {
      const behind = rgb(tokens[surface] || "");
      if (!behind) continue;
      const ratio = contrast(colour, behind);
      if (ratio < WCAG.nonText) problems.push(`the ${scheme} focus ring is ${ratio.toFixed(2)}:1 on --${surface} ${tokens[surface]}, below ${WCAG.nonText}:1`);
    }
  }
  return problems;
}

/**
 * accent.css: the site's accent, and every dark token under both dark selectors, written from one
 * list so the palette is never typed twice (#420). The dark list is the library's dark palette, then
 * the light accent, then the dark accent: the same cascade the accent had before data-theme, where a
 * light accent token the dark accent does not name also held in dark mode.
 * @param {any} theme
 * @param {Record<string, string>} libraryDark
 */
function accentCss(theme, libraryDark, lightOnly = false) {
  if (lightOnly) {
    return `/* The site's accent tokens, written by site.mjs from site-source/site.json (theme). Light only:
   there is no dark palette and no appearance choice (workbench#2238). Edit site.json, never this file. */
:root {
${Object.entries(theme.light).map(([k, v]) => `  --${k}: ${v};`).join("\n")}
}
`;
  }
  const block = (/** @type {Record<string, string>} */ tokens, /** @type {string} */ indent) =>
    Object.entries(tokens).map(([k, v]) => `${indent}--${k}: ${v};`).join("\n");
  const dark = { ...libraryDark, ...theme.light, ...theme.dark };
  return `/* The site's accent and dark tokens, written by site.mjs from site-source/site.json (theme)
   and the library's dark palette in main.css. Edit those, never this file. Dark applies under the
   system preference unless the visitor chose Light, and whenever the visitor chose Dark. */
:root {
${block(theme.light, "  ")}
}

@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
${block(dark, "    ")}
  }
}

:root[data-theme="dark"] {
${block(dark, "  ")}
}
`;
}

function revision() {
  try {
    return execFileSync("git", ["-C", ASSETS, "rev-parse", "HEAD"], { encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] }).trim();
  } catch {
    return "unknown";
  }
}

/**
 * Every file the build writes, as a map from the path under the output folder to its content.
 * @param {string} source
 */
export function render(source, productPath = "product.json", output = "site", siteDir = "site", releasesPath = "") {
  const schema = JSON.parse(read(path.join(ASSETS, "site.schema.json")));
  const sitePath = path.join(source, "site.json");
  if (!fs.existsSync(sitePath)) throw new DataError(`${sitePath}: not found`);
  let site;
  try {
    site = JSON.parse(read(sitePath));
  } catch (error) {
    throw new DataError(`${sitePath}: ${/** @type {Error} */ (error).message}`);
  }
  check(site, schema, "site", schema);
  if (output === "tablet") site.theme.mode = "light";
  const paths = new Set();
  site.pages.forEach((/** @type {any} */ page, /** @type {number} */ i) => {
    if (paths.has(page.path)) throw new DataError(`site.pages[${i}].path: ${page.path} appears twice`);
    paths.add(page.path);
  });
  if (!paths.has("index.html")) throw new DataError("site.pages: needs the home page, index.html");
  let product = null;
  if (fs.existsSync(productPath)) {
    try {
      product = JSON.parse(read(productPath));
    } catch (error) {
      throw new DataError(`${productPath}: ${/** @type {Error} */ (error).message}`);
    }
  }
  // A template page comes only from the kit: site.json may not carry its own (#2725).
  const helpPath = path.join(source, "help.json");
  let help = null;
  if (fs.existsSync(helpPath)) {
    try {
      help = JSON.parse(read(helpPath));
    } catch (error) {
      throw new DataError(`${helpPath}: ${/** @type {Error} */ (error).message}`);
    }
  }
  let releases;
  if (releasesPath) {
    if (!product) throw new DataError(`--releases ${releasesPath}: needs ${productPath}`);
    try {
      releases = JSON.parse(read(releasesPath));
    } catch (error) {
      throw new DataError(`${releasesPath}: ${/** @type {Error} */ (error).message}`);
    }
  }
  for (const kit of kitPages(product, site.product.name, help, releases)) {
    if (paths.has(kit.path)) throw new DataError(`site.pages: ${kit.path} is a kit page of ${productPath}; remove it from site.json`);
    site.pages.push(kit);
  }

  const fragment = (/** @type {string} */ name, /** @type {string} */ where) => {
    const file = path.join(source, "fragments", `${name}.html`);
    if (!fs.existsSync(file)) throw new DataError(`site.${where}: fragment ${name} not found at ${file}`);
    return read(file).replace(/\n+$/, "");
  };
  const page = renderer(site, fragment);
  /** @type {Map<string, string | Buffer>} */
  const files = new Map();
  for (const rel of LIBRARY) files.set(rel, fs.readFileSync(path.join(ASSETS, rel)));
  const lightOnly = site.theme.mode === "light";
  if (!lightOnly && !(site.theme.background.dark && site.theme.accent.dark)) {
    throw new DataError("site.theme: background.dark and accent.dark are required unless theme.mode is \"light\"");
  }
  const libraryCss = read(path.join(ASSETS, "styles/main.css"));
  const faint = focusRingProblems(libraryCss, site.theme, lightOnly);
  if (faint.length) throw new DataError(`site.theme.accent: ${faint.join("; ")} (WCAG 1.4.11)`);
  if (lightOnly) {
    files.set("styles/main.css", lightLibraryCss(libraryCss));
    files.set("scripts/main.js", lightLibraryJs(read(path.join(ASSETS, "scripts/main.js"))));
  }
  files.set("styles/accent.css", accentCss(site.theme.accent, lightOnly ? {} : libraryDarkTokens(read(path.join(ASSETS, "styles/main.css"))), lightOnly));
  site.pages.forEach((/** @type {any} */ p, /** @type {number} */ i) => files.set(p.path, page(p, i)));
  if (output === "offline" || output === "tablet") {
    // A tablet plugin has no update window: its output is the sign-in result pages only.
    const wanted = output === "tablet" ? TABLET_PAGE : OFFLINE_PAGE;
    /** @type {Map<string, string | Buffer>} */
    const offline = new Map();
    for (const [rel, html] of files) {
      if (wanted.test(rel)) offline.set(rel, offlinePage(String(html), files, siteDir, site.product.host, rel));
    }
    if (!offline.size) {
      throw new DataError(output === "tablet" ? `${productPath}: no sign-in service, so there is no tablet page to write`
        : `${productPath}: no sign-in service and no update page, so there is no offline page to write`);
    }
    return offline;
  }
  /** @type {Record<string, string>} */
  const hashes = {};
  for (const [rel, data] of [...files.entries()].sort(([a], [b]) => a.localeCompare(b))) hashes[rel] = sha256(data);
  files.set(MANIFEST, JSON.stringify({ generator: "skill-deck skills/bench-setup/scripts/site.mjs", revision: revision(), ...(lightOnly ? { appearance: "light" } : {}), files: hashes }, null, 2) + "\n");
  return files;
}

/** The kit pages an app shows offline: the sign-in result pages and the update page (url-standard.md section 8). */
const OFFLINE_PAGE = /^(callback\/[^/]+\/[^/]+\.html|release-notes\/[^/]+\/update\/index\.html)$/;
/** The kit pages a tablet plugin serves: the sign-in result pages only. */
const TABLET_PAGE = /^callback\/[^/]+\/[^/]+\.html$/;
const MEDIA = /** @type {Record<string, string>} */ ({ ".png": "image/png", ".svg": "image/svg+xml", ".jpg": "image/jpeg", ".webp": "image/webp" });

/**
 * One site page made self-contained for an app's offline output (#2725): every stylesheet inlined,
 * every image a data URL read from siteDir, no script and no appearance control (it needs one), and
 * every site link absolute and marked data-site, so the page requests nothing, its links still reach
 * the site, and they carry no leaves-the-site arrow.
 * @param {string} html @param {Map<string, string | Buffer>} files @param {string} siteDir
 * @param {string} host @param {string} where
 */
export function offlinePage(html, files, siteDir, host, where) {
  const asset = (/** @type {string} */ ref) => {
    const rel = ref.replace(/^\//, "");
    const built = files.get(rel);
    if (built !== undefined) return Buffer.from(built);
    const file = path.join(siteDir, rel);
    if (!ref.startsWith("/") || !fs.existsSync(file)) throw new DataError(`${where}: ${ref} is not in ${siteDir}, so the offline page cannot inline it`);
    return fs.readFileSync(file);
  };
  const page = html
    .replace(/\s*<!-- Before the first paint[\s\S]*?-->/, "")
    .replace(/\s*<script\b[^>]*>[\s\S]*?<\/script>/g, "")
    .replace(/\s*<div class="theme-switch"[\s\S]*?<\/div>/, "")
    .replace(/<link rel="stylesheet" href="([^"]+)">/g, (_all, ref) => `<style>\n${asset(ref).toString("utf8").trimEnd()}\n</style>`)
    .replace(/\s*<link\b[^>]*>/g, "")
    .replace(/ src="([^"]+)"/g, (_all, ref) => {
      const type = MEDIA[path.extname(ref).toLowerCase()];
      if (!type) throw new DataError(`${where}: ${ref} has no image type the offline page can inline`);
      return ` src="data:${type};base64,${asset(ref).toString("base64")}"`;
    })
    .replace(/ href="\/(?!\/)/g, ` data-site href="${siteBase(host)}/`);
  // The guarantee, checked on the result rather than trusted from the rewrites above.
  const loads = page.match(/<script\b|<link\b|<iframe\b| src="(?!data:)[^"]*"|url\((?!["']?data:)[^)]*\)|@import/g);
  if (loads) throw new DataError(`${where}: the offline page still loads ${loads[0]}`);
  return page;
}

/**
 * True when two pages differ only in whitespace, so `build --check` passes a re-indented page and still
 * fails an edited fixed text, tag or attribute (#2725). A page with `<pre>` or `<textarea>`, where
 * whitespace shows, compares exactly.
 * shortcut: whitespace between tags is dropped, so a removed space between two inline links passes;
 * compare text nodes if a page ever depends on that space.
 * @param {string} a
 * @param {string} b
 */
export function sameMarkup(a, b) {
  if (/<(pre|textarea)\b/i.test(a + b)) return a === b;
  const squeeze = (/** @type {string} */ html) => html.replace(/\s+/g, " ").replace(/>\s+</g, "><").trim();
  return squeeze(a) === squeeze(b);
}

function main() {
  let parsed;
  try {
    parsed = parseArgs({
      allowPositionals: true,
      options: { source: { type: "string", default: "site-source" }, out: { type: "string", default: "site" }, check: { type: "boolean", default: false },
        product: { type: "string", default: "product.json" }, output: { type: "string", default: "site" },
        site: { type: "string", default: "site" }, releases: { type: "string", default: "" } },
    });
  } catch (error) {
    console.error(`site: ${/** @type {Error} */ (error).message}`);
    return EXIT.usage;
  }
  const [command] = parsed.positionals;
  const { source, out, check: checkOnly, product, output, site: siteDir, releases } = parsed.values;
  const offlineOut = (output === "offline" || output === "tablet") && out !== siteDir;
  if (command !== "build" || parsed.positionals.length !== 1 || !(output === "site" || offlineOut)) {
    console.error("usage: site.mjs build [--check] [--source DIR] [--out DIR] [--product FILE] [--releases FILE]\n" +
      "       site.mjs build --output offline|tablet --out DIR [--check] [--site DIR]   (DIR is not the site folder)");
    return EXIT.usage;
  }
  let files;
  try {
    files = render(/** @type {string} */ (source), /** @type {string} */ (product), output, /** @type {string} */ (siteDir), /** @type {string} */ (releases));
  } catch (error) {
    if (error instanceof DataError) {
      console.error(`site: ${error.message}`);
      return EXIT.data;
    }
    throw error;
  }
  if (checkOnly) {
    const drift = [];
    for (const [rel, data] of files) {
      if (rel === MANIFEST) continue;
      const file = path.join(/** @type {string} */ (out), rel);
      if (!fs.existsSync(file)) { drift.push(rel); continue; }
      const disk = fs.readFileSync(file);
      if (sha256(disk) === sha256(data)) continue;
      if (rel.endsWith(".html") && sameMarkup(disk.toString("utf8"), data.toString())) continue;
      drift.push(rel);
    }
    for (const rel of drift) console.error(`site: ${rel} differs from a fresh build; run site.mjs build`);
    if (drift.length) return EXIT.data;
    console.log(`site: OK (${files.size - (files.has(MANIFEST) ? 1 : 0)} files match ${source})`);
    return EXIT.ok;
  }
  for (const [rel, data] of files) {
    const file = path.join(/** @type {string} */ (out), rel);
    fs.mkdirSync(path.dirname(file), { recursive: true });
    fs.writeFileSync(file, data);
  }
  console.log(`site: wrote ${files.size} files to ${out}`);
  return EXIT.ok;
}

/** True when Node runs this file, also through a symlink: compare real paths on both sides (#2458). */
function invokedDirectly() {
  if (!process.argv[1]) return false;
  try { return fs.realpathSync(process.argv[1]) === fs.realpathSync(fileURLToPath(import.meta.url)); } catch { return false; }
}

if (invokedDirectly()) {
  process.exitCode = main();
}
