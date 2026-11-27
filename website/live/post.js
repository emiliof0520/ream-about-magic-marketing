import { createPostStore } from "/js/wix/post-store.js";
import { postMetaLine } from "/js/wix/posts.js";
import { imgSrc } from "/js/wix/media.js";

var root = document.getElementById("post");
var relatedSec = document.getElementById("related");
var relatedGrid = document.getElementById("related-grid");
var slug = new URLSearchParams(location.search).get("slug") || "";

function esc(s) {
  return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
    return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
  });
}
function postHref(sl) { return "/post.html?slug=" + encodeURIComponent(sl); }

function setMeta(name, value, attr) {
  attr = attr || "name";
  var el = document.querySelector("meta[" + attr + '="' + name + '"]');
  if (!el) { el = document.createElement("meta"); el.setAttribute(attr, name); document.head.appendChild(el); }
  el.setAttribute("content", value);
}

function relatedCard(p) {
  var cover = p.coverUrl
    ? '<img class="jcard-img" src="' + esc(imgSrc(p.coverUrl, 800, 450)) + '" alt="' + esc(p.coverAlt) + '" width="800" height="450" loading="lazy">'
    : '<div class="jcard-img jcard-noimg" aria-hidden="true"><svg><use href="#spark"/></svg></div>';
  var meta = postMetaLine(p);
  return '<article class="jcard"><a class="jcard-link" href="' + postHref(p.slug) + '">' + cover +
    '<div class="jcard-body"><h3 class="jcard-title">' + esc(p.title) + "</h3>" +
    (meta ? '<time class="jcard-meta" datetime="' + esc(p.dateISO) + '">' + esc(meta) + "</time>" : "") +
    "</div></a></article>";
}

if (!slug) {
  root.innerHTML = notFoundHtml();
} else {
  var store = createPostStore({ slug: slug });
  var built = false;
  var likeEl = null;

  function renderLike(s) {
    if (!likeEl) return;
    likeEl.setAttribute("aria-pressed", String(s.isLiked));
    likeEl.disabled = s.liking;
    var count = s.likeCountLoaded && s.likeCount !== undefined ? " " + s.likeCount : "";
    likeEl.querySelector(".like-text").textContent = (s.isLiked ? "Loved it" : "Love this post") + count;
  }

  function render(s) {
    if (s.notFound) {
      root.innerHTML = notFoundHtml();
      document.title = "Post not found | The Magic Journal";
      return;
    }
    if (!s.post) {
      if (s.error) root.innerHTML = '<p class="journal-status is-error">Sorry, this post couldn\'t load right now. Please refresh the page in a moment.</p>';
      return;
    }
    var p = s.post;
    if (!built) {
      built = true;
      document.title = (p.seoTitle || p.title) + " | The Magic Journal";
      if (p.seoDescription) { setMeta("description", p.seoDescription); setMeta("og:description", p.seoDescription, "property"); }
      setMeta("og:title", p.seoTitle || p.title, "property");
      if (p.coverUrl) setMeta("og:image", imgSrc(p.coverUrl, 1200, 630), "property");

      var cats = (s.categories || []).map(function (c) { return esc(c.label); }).join(" · ");
      var meta = postMetaLine(p);
      var byline = p.authorName ? '<span class="post-author">' +
        (p.authorAvatarUrl ? '<img src="' + esc(imgSrc(p.authorAvatarUrl, 80, 80)) + '" alt="" width="40" height="40">' : "") +
        "By " + esc(p.authorName) + "</span>" : "";
      root.innerHTML =
        '<header class="post-head">' +
          (cats ? '<p class="script post-cats">' + cats + "</p>" : "") +
          "<h1>" + esc(p.title) + "</h1>" +
          '<p class="post-meta">' + byline + (meta ? '<time datetime="' + esc(p.dateISO) + '">' + esc(meta) + "</time>" : "") + "</p>" +
        "</header>" +
        (p.coverUrl ? '<img class="post-cover" src="' + esc(imgSrc(p.coverUrl, 1400, 788)) + '" alt="' + esc(p.coverAlt) + '" width="1400" height="788">' : "") +
        '<div class="prose" id="post-body"></div>' +
        '<div class="post-foot">' +
          '<button type="button" class="like-btn" aria-pressed="false"><svg aria-hidden="true"><use href="#spark"/></svg><span class="like-text">Love this post</span></button>' +
          ((s.tags || []).length ? '<ul class="post-tags">' + s.tags.map(function (t) { return "<li>#" + esc(t.label) + "</li>"; }).join("") + "</ul>" : "") +
        "</div>" +
        '<aside class="post-quote">' +
          '<p class="script">planning a trip like this?</p>' +
          "<p>I'll handle the details for you. Planning is free when you book a vacation package.</p>" +
          '<a class="btn" href="/#quote">Get my free quote</a>' +
        "</aside>";
      var body = document.getElementById("post-body");
      if (p.bodyHtml) body.innerHTML = p.bodyHtml;
      else (p.paragraphs || []).forEach(function (t) { var el = document.createElement("p"); el.textContent = t; body.appendChild(el); });
      likeEl = root.querySelector(".like-btn");
      likeEl.addEventListener("click", function () { store.toggleLike().catch(function () {}); });
    } else {
      var tagsHtml = (s.tags || []).length ? s.tags.map(function (t) { return "<li>#" + esc(t.label) + "</li>"; }).join("") : "";
      var tagList = root.querySelector(".post-tags");
      if (tagsHtml && !tagList) {
        tagList = document.createElement("ul");
        tagList.className = "post-tags";
        root.querySelector(".post-foot").appendChild(tagList);
      }
      if (tagList) tagList.innerHTML = tagsHtml;
      var catEl = root.querySelector(".post-cats");
      var cats2 = (s.categories || []).map(function (c) { return esc(c.label); }).join(" · ");
      if (cats2 && !catEl) {
        catEl = document.createElement("p");
        catEl.className = "script post-cats";
        root.querySelector(".post-head").prepend(catEl);
      }
      if (catEl) catEl.innerHTML = cats2;
    }
    renderLike(s);

    if (s.related && s.related.length) {
      relatedSec.hidden = false;
      relatedGrid.innerHTML = s.related.map(relatedCard).join("");
    } else {
      relatedSec.hidden = true;
    }
  }

  store.subscribe(render);
  render(store.getState());
  store.start();
}

function notFoundHtml() {
  return '<div class="journal-empty"><svg aria-hidden="true"><use href="#spark"/></svg>' +
    "<h1>This post has vanished like pixie dust</h1>" +
    '<p>It may have been moved or taken down. <a href="/journal.html">See all Journal posts</a>.</p></div>';
}