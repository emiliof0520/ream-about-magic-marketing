import { createFormStore, FORM_ERROR, otherText, otherValue } from "/js/wix/form-store.js";

var FORM_ID = "95dfa169-4872-46de-b427-02c01a3f7dbb";
var OTHER = "__other__";
var formEl = document.getElementById("quote-form");
var store = createFormStore({ formId: FORM_ID });
var lastKey = "";
var preset = formEl.getAttribute("data-preset");
var presetDone = false;

function esc(s) {
  return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}
function inputType(c) {
  return { email: "email", url: "url", phone: "tel", password: "password", number: "number", date: "date", time: "time", datetime: "datetime-local" }[c] || "text";
}
function visibleFields(s) {
  if (!s.form) return [];
  var step = s.form.steps[s.step];
  return s.form.fields.filter(function (f) { return !step || !f.stepId || f.stepId === step.id; });
}
function fieldByTarget(s, target) {
  if (!s.form) return null;
  for (var i = 0; i < s.form.fields.length; i++) if (s.form.fields[i].target === target) return s.form.fields[i];
  return null;
}
function toPhone(v) {
  var t = String(v || "").trim();
  if (!t) return "";
  var digits = t.replace(/\D/g, "");
  if (t.charAt(0) === "+") return "+" + digits;
  if (digits.length === 10) return "+1" + digits;
  if (digits.length === 11 && digits.charAt(0) === "1") return "+" + digits;
  return t;
}
function isOther(f, v) {
  return !!f.otherOption && v != null && v !== "" && otherText(f, v) !== null;
}
function reqMark(f, s) {
  if (!f.required) return "";
  var ind = s.form.requiredIndicator;
  if (ind === "NONE") return "";
  return ind === "TEXT" ? ' <span class="req">(required)</span>' : ' <span class="req" aria-hidden="true">*</span>';
}

function fieldHtml(f, s) {
  var v = s.values[f.target], id = "f_" + f.target, html = "";
  var label = f.showLabel === false ? "" : esc(f.label) + reqMark(f, s);
  var aria = (f.required ? " required" : "") + (f.readOnly ? " disabled" : "") + ' aria-describedby="' + id + '_err"';
  var labelAttr = f.showLabel === false ? ' aria-label="' + esc(f.label) + '"' : "";

  if (f.control === "checkboxGroup" || f.control === "tags" || f.control === "radio") {
    var multi = f.control !== "radio";
    var arr = multi ? (Array.isArray(v) ? v : []) : v;
    html += '<fieldset class="field" id="' + id + '"><legend>' + (label || esc(f.label)) + "</legend><div class=\"opts\">";
    (f.choices || []).forEach(function (c, i) {
      var on = multi ? arr.indexOf(c.value) >= 0 : arr === c.value;
      html += '<label class="opt"><input type="' + (multi ? "checkbox" : "radio") + '" name="' + esc(f.target) + '" value="' + esc(c.value) + '"' + (on ? " checked" : "") + (f.readOnly ? " disabled" : "") + "> " + esc(c.label) + "</label>";
    });
    html += "</div>";
  } else {
    html += '<div class="field">';
    if (f.control !== "checkbox") html += '<label for="' + id + '"' + (f.showLabel === false ? ' class="skip"' : "") + ">" + esc(f.label) + reqMark(f, s) + "</label>";
    if (f.control === "textarea") {
      var max = f.validation && f.validation.maxLength ? ' maxlength="' + f.validation.maxLength + '"' : "";
      html += '<textarea id="' + id + '" name="' + esc(f.target) + '" placeholder="' + esc(f.placeholder) + '"' + max + aria + labelAttr + ">" + esc(v || "") + "</textarea>";
    } else if (f.control === "select") {
      var other = isOther(f, v);
      html += '<select id="' + id + '" name="' + esc(f.target) + '"' + aria + labelAttr + '><option value="">Choose one</option>';
      (f.choices || []).forEach(function (c) {
        html += '<option value="' + esc(c.value) + '"' + (!other && v === c.value ? " selected" : "") + ">" + esc(c.label) + "</option>";
      });
      if (f.otherOption) html += '<option value="' + OTHER + '"' + (other ? " selected" : "") + ">" + esc(f.otherOption.label || "Other") + "</option>";
      html += "</select>";
      if (other) html += '<input type="text" class="other-input" name="' + esc(f.target) + '__other" aria-label="' + esc(f.label) + ', other" placeholder="Tell me more" value="' + esc(otherText(f, v) || "") + '" style="margin-top:8px">';
    } else if (f.control === "file") {
      var files = Array.isArray(v) ? v : [];
      html += '<label class="photo-drop" for="' + id + '"><span class="photo-btn">&#128247; Add photos</span><span class="photo-hint">Up to 3 photos · JPG, PNG or HEIC</span></label>';
      html += '<input id="' + id + '" class="photo-input" type="file" accept="image/*" multiple name="' + esc(f.target) + '"' + aria + '>';
      html += '<div class="photo-list">' + files.map(function (fl, i) {
        var url = (typeof File !== "undefined" && fl instanceof File) ? URL.createObjectURL(fl) : "";
        return '<span class="photo-thumb">' + (url ? '<img src="' + url + '" alt="">' : "") + '<button type="button" class="photo-x" data-i="' + i + '" data-name="' + esc(f.target) + '" aria-label="Remove photo">&times;</button></span>';
      }).join("") + "</div>";
    } else if (f.control === "rating") {
      html += '<div class="stars" role="radiogroup" aria-label="' + esc(f.label) + '">';
      for (var r = 5; r >= 1; r--) {
        html += '<input type="radio" id="' + id + '_' + r + '" name="' + esc(f.target) + '" value="' + r + '"' + (Number(v) === r ? " checked" : "") + '><label for="' + id + '_' + r + '" title="' + r + ' star' + (r > 1 ? "s" : "") + '">&#9733;</label>';
      }
      html += "</div>";
    } else if (f.control === "checkbox") {
      html += '<label class="opt" for="' + id + '"><input id="' + id + '" type="checkbox" name="' + esc(f.target) + '"' + (v === true ? " checked" : "") + aria + "> " + esc(f.label) + reqMark(f, s) + "</label>";
    } else if (["payment", "appointment", "unknown", "signature", "address"].indexOf(f.control) >= 0) {
      html += '<p class="help">This question can\'t be answered here yet. Please mention it in your message.</p>';
    } else {
      var val = f.validation || {};
      var extra = (val.minimum != null ? ' min="' + val.minimum + '"' : "") + (val.maximum != null ? ' max="' + val.maximum + '"' : "") + (val.multipleOf != null ? ' step="' + val.multipleOf + '"' : "");
      var ac = { email: ' autocomplete="email"', phone: ' autocomplete="tel"' }[f.control] || (f.identifier === "CONTACTS_FIRST_NAME" ? ' autocomplete="name"' : "");
      html += '<input id="' + id + '" type="' + inputType(f.control) + '" name="' + esc(f.target) + '" value="' + esc(v == null ? "" : v) + '" placeholder="' + esc(f.placeholder || (f.control === "phone" ? "(555) 123-4567" : "")) + '"' + extra + ac + aria + labelAttr + ">";
    }
  }
  if (f.description) html += '<p class="help">' + esc(f.description) + "</p>";
  else if (f.control === "phone") html += '<p class="help">US numbers work as-is. Outside the US, start with + and your country code.</p>';
  html += '<p class="err" id="' + id + '_err" role="alert" hidden></p>';
  html += f.control === "checkboxGroup" || f.control === "tags" || f.control === "radio" ? "</fieldset>" : "</div>";
  return html;
}

function structureKey(s) {
  if (!s.form) return "loading:" + (s.errors[FORM_ERROR] ? "err" : "");
  if (s.closed) return "closed";
  if (s.outcome) return "done";
  return "step" + s.step + ":" + visibleFields(s).map(function (f) {
    return f.target + (f.required ? "!" : "") + (isOther(f, s.values[f.target]) ? "o" : "") + (f.control === "file" ? "#" + ((s.values[f.target] || []).length) : "");
  }).join(",");
}

function build(s) {
  if (!s.form) {
    formEl.innerHTML = s.errors[FORM_ERROR]
      ? '<p class="form-error" role="alert">' + esc(s.errors[FORM_ERROR]) + '</p><p>You can also reach me on <a href="https://www.instagram.com/dreamaboutmagic05/">Instagram</a>.</p>'
      : '<p class="loading">Loading the form…</p>';
    return;
  }
  if (s.closed) {
    formEl.innerHTML = "<p>" + esc(s.form.disabledMessage || "The review form is taking a short break. Please message me on Instagram @dreamaboutmagic05 in the meantime.") + "</p>";
    return;
  }
  if (s.outcome) {
    var msg = s.outcome.message || "Your review means the world to me.";
    formEl.innerHTML = '<div class="thanks" role="status"><svg aria-hidden="true"><use href="#spark"/></svg><h3>Thank you so much!</h3>' +
      msg.split("\n").map(function (l) { return "<p>" + esc(l) + "</p>"; }).join("") + "</div>";
    return;
  }
  var steps = s.form.steps, last = s.step >= steps.length - 1, html = "";
  if (steps.length > 1) {
    html += '<ol class="progress" aria-label="Form progress">' + steps.map(function (st, i) {
      return "<li" + (i === s.step ? ' aria-current="step"' : "") + ">" + (i + 1) + ". " + esc(st.name || "Step " + (i + 1)) + "</li>";
    }).join("") + "</ol>";
  }
  html += '<p class="form-error" role="alert" hidden></p>';
  html += visibleFields(s).map(function (f) { return fieldHtml(f, s); }).join("");
  html += '<div class="form-actions"><button type="submit" class="btn" id="primary">' +
    esc(last ? s.form.submitText || "Send my review" : s.form.nextText || "Next") + "</button>";
  if (s.step > 0) html += '<button type="button" class="link-btn" id="back">' + esc(s.form.previousText || "Back") + "</button>";
  html += "</div>";
  formEl.innerHTML = html;
}

function patch(s) {
  if (!s.form || s.closed || s.outcome) return;
  var fe = formEl.querySelector(".form-error");
  if (fe) { var m = s.errors[FORM_ERROR]; fe.hidden = !m; fe.textContent = m || ""; }
  visibleFields(s).forEach(function (f) {
    var id = "f_" + f.target, err = s.errors[f.target];
    var p = document.getElementById(id + "_err");
    if (p) { p.hidden = !err; p.textContent = err || ""; }
    var ctl = document.getElementById(id);
    if (ctl) { if (err) ctl.setAttribute("aria-invalid", "true"); else ctl.removeAttribute("aria-invalid"); }
  });
  var btn = document.getElementById("primary");
  if (btn) { btn.disabled = !!s.loading; btn.setAttribute("aria-busy", s.loading ? "true" : "false"); }
}

function render(s) {
  if (preset && !presetDone && s.form) {
    presetDone = true;
    var pf = s.form.fields.filter(function (f) { return (f.choices || []).some(function (c) { return c.value === preset; }); })[0];
    if (pf && !s.values[pf.target]) { store.setValue(pf.target, preset); s = store.getState(); }
  }
  var key = structureKey(s);
  if (key !== lastKey) {
    var focused = document.activeElement && formEl.contains(document.activeElement) ? document.activeElement.name : null;
    build(s);
    lastKey = key;
    if (focused) { var el = formEl.querySelector('[name="' + focused + '"]'); if (el && el.type !== "checkbox" && el.type !== "radio") el.focus(); }
    if (s.outcome) document.getElementById("review").scrollIntoView({ behavior: "smooth", block: "start" });
  }
  patch(s);
}

function onChange(e) {
  var t = e.target, name = t.name;
  if (!name) return;
  var s = store.getState();
  if (/__other$/.test(name)) {
    var target = name.replace(/__other$/, "");
    store.setValue(target, otherValue(fieldByTarget(s, target), t.value));
    return;
  }
  var f = fieldByTarget(s, name);
  if (!f) return;
  if (f.control === "checkboxGroup" || f.control === "tags") {
    var vals = Array.prototype.slice.call(formEl.querySelectorAll('input[name="' + name + '"]:checked')).map(function (x) { return x.value; });
    store.setValue(name, vals);
  } else if (f.control === "checkbox") {
    store.setValue(name, t.checked);
  } else if (f.control === "select" && t.value === OTHER) {
    store.setValue(name, otherValue(f, " "));
  } else if (f.control === "phone") {
    store.setValue(name, toPhone(t.value));
  } else if (f.control === "file") {
    var cur = Array.isArray(s.values[name]) ? s.values[name] : [];
    var add = Array.prototype.slice.call(t.files || []);
    store.setValue(name, cur.concat(add).slice(0, 3));
    t.value = "";
    lastKey = "";
  } else if (f.control === "rating") {
    store.setValue(name, Number(t.value));
  } else if (f.control === "number") {
    store.setValue(name, t.value === "" ? undefined : Number(t.value));
  } else {
    store.setValue(name, t.value);
  }
}

formEl.addEventListener("input", function (e) { if (e.target.type !== "file") onChange(e); });
formEl.addEventListener("change", function (e) { if (e.target.type === "checkbox" || e.target.type === "radio" || e.target.type === "file" || e.target.tagName === "SELECT") onChange(e); });
formEl.addEventListener("focusout", function (e) {
  var n = e.target.name;
  if (n && !/__other$/.test(n) && fieldByTarget(store.getState(), n)) store.validate(n);
});
formEl.addEventListener("click", function (e) {
  if (e.target && e.target.id === "back") { store.previous(); }
  if (e.target && e.target.classList && e.target.classList.contains("photo-x")) {
    var nm = e.target.getAttribute("data-name"), idx = Number(e.target.getAttribute("data-i"));
    var arr = (store.getState().values[nm] || []).slice(); arr.splice(idx, 1); store.setValue(nm, arr);
  }
});
formEl.addEventListener("submit", function (e) {
  var s = store.getState();
  if (s.form && s.step < s.form.steps.length - 1) store.next(e); else store.submit(e);
});

store.subscribe(render);
render(store.getState());
store.start();