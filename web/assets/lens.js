/* nxus — progressive enhancement for compare, feedback and
   session-local research events. No network calls; nothing leaves the browser. */
(function () {
  'use strict';

  var STORAGE_KEY = 'nxus_lens_events';

  function nowISO() { return new Date().toISOString(); }

  function readEvents() {
    try { return JSON.parse(window.sessionStorage.getItem(STORAGE_KEY) || '[]'); }
    catch (e) { return []; }
  }

  function record(type, meta) {
    try {
      var ev = { type: type, at: nowISO(), page: (location.pathname.split('/').pop() || 'index.html') };
      if (meta) { Object.keys(meta).forEach(function (k) { ev[k] = meta[k]; }); }
      var list = readEvents();
      list.push(ev);
      if (list.length > 200) list = list.slice(-200);
      window.sessionStorage.setItem(STORAGE_KEY, JSON.stringify(list));
    } catch (e) { /* storage unavailable: continue without recording */ }
  }

  window.nxus_LENS_RESEARCH = { record: record, events: readEvents };

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  function badge(status) {
    var labels = { verified: 'Verified source', reported: 'Reported claim', illustrative: 'Illustrative', unknown: 'Not known' };
    return '<span class="badge badge--' + esc(status) + '">' + esc(labels[status] || status) + '</span>';
  }

  function periodText(o) {
    var a = String(o.period_start || ''), b = String(o.period_end || '');
    if (!a && !b) return 'Not stated';
    if (a === b || !b) return a;
    return a + '–' + b;
  }

  function cellHtml(obs) {
    if (!obs) return '<span class="cellmeta">No observation included</span>';
    var html = '<span class="cellvalue">' + esc(obs.display_value) + '</span>' + badge(obs.evidence_status);
    html += '<span class="cellmeta">' + esc(obs.geographic_scope) + ' · ' + esc(periodText(obs)) + '</span>';
    return html;
  }

  function initCompare(data) {
    var selA = document.getElementById('product-a');
    var selB = document.getElementById('product-b');
    var out = document.getElementById('compare-output');
    if (!selA || !selB || !out || !data || !window.nxus_COMPARE) return;
    var C = window.nxus_COMPARE;
    var products = data.products.slice().sort(function (x, y) { return x.order - y.order; });
    var regions = {};
    data.regions.forEach(function (r) { regions[r.id] = r; });

    function fill(select, chosen) {
      select.innerHTML = products.map(function (p) {
        return '<option value="' + esc(p.slug) + '"' + (p.slug === chosen ? ' selected' : '') + '>' + esc(p.name) + ' — ' + esc(p.category) + '</option>';
      }).join('');
    }

    var params = new URLSearchParams(location.search);
    var first = params.get('product');
    var exists = products.some(function (p) { return p.slug === first; });
    var a = exists ? first : products[0].slug;
    var b = (products.filter(function (p) { return p.slug !== a; })[0] || products[0]).slug;
    fill(selA, a);
    fill(selB, b);

    function bySlug(slug) {
      for (var i = 0; i < products.length; i++) { if (products[i].slug === slug) return products[i]; }
      return products[0];
    }

    function render(recordEvent) {
      var pA = bySlug(selA.value);
      var pB = bySlug(selB.value);
      var result = C.comparePair(data, pA, pB);
      var rA = regions[pA.origin_region_id] || {};
      var rB = regions[pB.origin_region_id] || {};
      var rows = result.rows.map(function (row) {
        return '<tr>' +
          '<th scope="row" class="rowlabel">' + esc(row.label) + '<br><span class="cellmeta">' + esc(row.note) + '</span></th>' +
          '<td>' + cellHtml(row.a) + '</td>' +
          '<td>' + cellHtml(row.b) + '</td>' +
          '<td><span class="comp ' + row.comparability.css + '"><strong>' + esc(row.comparability.label) + '</strong>' + esc(row.comparability.reason) + '</span></td>' +
          '</tr>';
      }).join('');
      out.innerHTML =
        '<div class="table-wrap" style="border:0;background:transparent">' +
        '<table class="comparison"><caption>Comparing ' + esc(pA.name) + ' and ' + esc(pB.name) + '. Rows compare like-for-like indicators only where unit, source, scope and reporting year match.</caption>' +
        '<thead><tr><th scope="col">Indicator</th>' +
        '<th scope="col">' + esc(pA.name) + '<span>' + esc(rA.name || '') + ', ' + esc(rA.country || '') + ' · illustrative profile</span></th>' +
        '<th scope="col">' + esc(pB.name) + '<span>' + esc(rB.name || '') + ', ' + esc(rB.country || '') + ' · illustrative profile</span></th>' +
        '<th scope="col">Comparability</th></tr></thead>' +
        '<tbody>' + rows + '</tbody></table></div>' +
        '<p class="small compare-note">This is a comparison of available evidence, not a ranking of products. Neither product is scored. A missing observation is not a sign of good or poor performance.</p>';
      if (recordEvent) record('comparison_completed', { a: pA.slug, b: pB.slug });
    }

    render(false);
    record('comparison_started', { a: selA.value, b: selB.value });
    selA.addEventListener('change', function () { record('comparison_changed', { a: selA.value, b: selB.value }); render(true); });
    selB.addEventListener('change', function () { record('comparison_changed', { a: selA.value, b: selB.value }); render(true); });
  }

  function initFeedback(data) {
    var forms = document.querySelectorAll('form.js-feedback');
    Array.prototype.forEach.call(forms, function (form) {
      var preferred = form.querySelector('#fb-preferred');
      if (preferred && data) {
        preferred.innerHTML = '<option value="none">No preference</option>' +
          data.products.map(function (p) { return '<option value="' + esc(p.slug) + '">' + esc(p.name) + '</option>'; }).join('');
      }
      var status = form.querySelector('.form-status');
      var result = form.querySelector('.form-result');
      var download = form.querySelector('.js-feedback-download');
      var blobUrl = null;

      form.addEventListener('submit', function (event) {
        event.preventDefault();
        var factors = [];
        Array.prototype.forEach.call(form.querySelectorAll('input[name="factor"]:checked'), function (c) { factors.push(c.value); });
        var useful = form.querySelector('input[name="useful"]:checked');
        var response = {
          type: 'nxus_product_lens_feedback',
          submitted_at: nowISO(),
          page: location.pathname.split('/').pop() || 'index.html',
          preferred_product: preferred ? preferred.value : 'unset',
          influence_factors: factors,
          usefulness: useful ? useful.value : 'unset',
          free_text: (form.querySelector('textarea[name="free_text"]') || {}).value || '',
          note: 'Response generated in the browser. Nothing has been sent to a server. The reviewer chooses whether to share this file.',
          events: readEvents()
        };
        record('feedback_submitted', { preferred: response.preferred_product });
        var blob = new Blob([JSON.stringify(response, null, 2)], { type: 'application/json' });
        if (blobUrl) URL.revokeObjectURL(blobUrl);
        blobUrl = URL.createObjectURL(blob);
        if (download) download.href = blobUrl;
        if (result) result.hidden = false;
        if (status) status.textContent = 'Your response is ready. Download it below if you would like to share it with the research team.';
        if (download) download.focus();
      });
    });
  }

  function initExport() {
    var buttons = document.querySelectorAll('[data-export-session]');
    Array.prototype.forEach.call(buttons, function (button) {
      button.addEventListener('click', function () {
        var blob = new Blob([JSON.stringify({ exported_at: nowISO(), events: readEvents() }, null, 2)], { type: 'application/json' });
        var url = URL.createObjectURL(blob);
        var a = document.createElement('a');
        a.href = url;
        a.download = 'nxus-lens-session.json';
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
      });
    });
  }

  function initEnquiry() {
    var form = document.querySelector('form.js-enquiry');
    if (!form) return;
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      function val(id) {
        var el = document.getElementById(id);
        return el ? String(el.value || '').trim() : '';
      }
      var subject = 'nxus pilot enquiry — ' + (val('enq-interest') || 'general');
      var lines = [
        'Role: ' + val('enq-role'),
        'Organisation: ' + (val('enq-org') || '(not given)'),
        'Name: ' + (val('enq-name') || '(not given)'),
        'Interest: ' + val('enq-interest'),
        'Product line(s): ' + (val('enq-product') || '(not given)'),
        'Region / origin: ' + (val('enq-region') || '(not given)'),
        '',
        'Decision we are trying to make:',
        val('enq-decision'),
        '',
        'Sent from the nxus website contact form.'
      ];
      var body = lines.join('\n');
      var href = 'mailto:mrkiruthu@gmail.com?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
      var link = form.querySelector('.js-enquiry-mailto');
      if (link) link.href = href;
      var preview = document.getElementById('enq-preview');
      if (preview) preview.value = 'To: mrkiruthu@gmail.com\nSubject: ' + subject + '\n\n' + body;
      var status = form.querySelector('.form-status');
      var result = form.querySelector('.form-result');
      if (status) status.textContent = 'Your message is ready. Open it in your email app, review it, and send it yourself.';
      if (result) result.hidden = false;
      record('pilot_enquiry_prepared', { interest: val('enq-interest'), role: val('enq-role') });
      if (link) link.focus();
    });
  }

  function init() {
    var data = window.nxus_LENS;
    var page = location.pathname.split('/').pop() || 'index.html';
    if (page.indexOf('product-') === 0) {
      record('product_viewed', { slug: page.replace(/^product-/, '').replace(/\.html$/, '') });
    }
    Array.prototype.forEach.call(document.querySelectorAll('details.prov'), function (details) {
      details.addEventListener('toggle', function () {
        if (!details.open) return;
        var obs = details.closest('.obs');
        var label = obs && obs.querySelector('.obs__label') ? obs.querySelector('.obs__label').textContent : '';
        record('resource_opened', { label: label });
      });
    });
    Array.prototype.forEach.call(document.querySelectorAll('a[href]'), function (a) {
      a.addEventListener('click', function () {
        var href = a.getAttribute('href') || '';
        if (href.indexOf('product-') === 0) record('product_opened', { href: href });
        else if (href.indexOf('compare.html') === 0) record('comparison_started', { href: href });
        else if (href.indexOf('http') === 0) record('outbound_link_clicked', { href: href });
      });
    });
    if (page === 'compare.html') initCompare(data);
    initFeedback(data);
    initEnquiry();
    initExport();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
