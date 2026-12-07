/*
 * dc-lite: a tiny renderer for the homepage template.
 * It reads the <template id="app"> markup, fills {{ holes }}, expands
 * <sc-for> and <sc-if>, and patches the live DOM in place so CSS
 * transitions keep working between renders.
 */
(function () {
  'use strict';

  var HOLE = /\{\{\s*([^}]+?)\s*\}\}/g;
  var WHOLE = /^\s*\{\{\s*([^}]+?)\s*\}\}\s*$/;

  function lookup(path, scope) {
    if (path === 'true') return true;
    if (path === 'false') return false;
    if (path === 'null') return null;
    if (/^-?\d+(\.\d+)?$/.test(path)) return Number(path);
    var parts = path.split('.');
    var v = scope;
    for (var i = 0; i < parts.length; i++) {
      if (v == null) return undefined;
      v = v[parts[i]];
    }
    return v;
  }

  function interp(str, scope) {
    return str.replace(HOLE, function (_, p) {
      var v = lookup(p, scope);
      return v == null ? '' : String(v);
    });
  }

  function child(scope, name, value, index) {
    var s = Object.create(scope);
    s[name] = value;
    s.$index = index;
    return s;
  }

  // Build a virtual tree from template nodes.
  function build(nodes, scope, out) {
    for (var i = 0; i < nodes.length; i++) {
      var n = nodes[i];
      if (n.nodeType === 3) {
        out.push({ text: interp(n.nodeValue, scope) });
        continue;
      }
      if (n.nodeType !== 1) continue;
      var tag = n.localName;
      if (tag === 'sc-for') {
        var listAttr = n.getAttribute('list') || '';
        var m = WHOLE.exec(listAttr);
        var list = m ? lookup(m[1], scope) : null;
        var as = n.getAttribute('as') || 'item';
        if (list && list.length) {
          for (var k = 0; k < list.length; k++) build(n.childNodes, child(scope, as, list[k], k), out);
        }
        continue;
      }
      if (tag === 'sc-if') {
        var vm = WHOLE.exec(n.getAttribute('value') || '');
        if (vm && lookup(vm[1], scope)) build(n.childNodes, scope, out);
        continue;
      }
      var v = { tag: tag, ns: n.namespaceURI, attrs: {}, on: {}, ref: null, children: [] };
      for (var a = 0; a < n.attributes.length; a++) {
        var at = n.attributes[a];
        var name = at.name;
        if (name.indexOf('hint-') === 0) continue;
        var whole = WHOLE.exec(at.value);
        if (name === 'ref') {
          if (whole) v.ref = lookup(whole[1], scope);
          continue;
        }
        if (name.length > 2 && name.slice(0, 2).toLowerCase() === 'on' && whole) {
          var fn = lookup(whole[1], scope);
          if (typeof fn === 'function') v.on[name.slice(2).toLowerCase()] = fn;
          continue;
        }
        if (whole) {
          var val = lookup(whole[1], scope);
          if (val === false || val == null) {
            if (name.indexOf('aria-') === 0) v.attrs[name] = String(val === false ? 'false' : '');
            continue;
          }
          v.attrs[name] = String(val);
        } else {
          v.attrs[name] = at.value.indexOf('{{') >= 0 ? interp(at.value, scope) : at.value;
        }
      }
      var src = tag === 'template' ? n.content.childNodes : n.childNodes;
      build(src, scope, v.children);
      out.push(v);
    }
    return out;
  }

  function create(v) {
    if (v.text !== undefined) return document.createTextNode(v.text);
    var el = v.ns && v.ns !== 'http://www.w3.org/1999/xhtml'
      ? document.createElementNS(v.ns, v.tag)
      : document.createElement(v.tag);
    el.__on = {};
    for (var k in v.attrs) el.setAttribute(k, v.attrs[k]);
    bindEvents(el, v.on);
    for (var i = 0; i < v.children.length; i++) el.appendChild(create(v.children[i]));
    if (typeof v.ref === 'function') v.ref(el);
    return el;
  }

  function bindEvents(el, on) {
    el.__on = el.__on || {};
    el.__hs = el.__hs || {};
    Object.keys(on).forEach(function (type) {
      if (!el.__hs[type]) {
        el.__hs[type] = function (e) { if (el.__on[type]) el.__on[type](e); };
        el.addEventListener(type, el.__hs[type]);
      }
    });
    Object.keys(el.__on).forEach(function (type) { if (!on[type]) el.__on[type] = null; });
    for (var t in on) el.__on[t] = on[t];
  }

  function same(el, v) {
    if (v.text !== undefined) return el.nodeType === 3;
    return el.nodeType === 1 && el.localName === v.tag && (el.namespaceURI || '') === (v.ns || el.namespaceURI || '');
  }

  function patch(parent, vlist) {
    var kids = parent.childNodes;
    for (var i = 0; i < vlist.length; i++) {
      var v = vlist[i];
      var el = kids[i];
      if (!el) { parent.appendChild(create(v)); continue; }
      if (!same(el, v)) { parent.replaceChild(create(v), el); continue; }
      if (v.text !== undefined) {
        if (el.nodeValue !== v.text) el.nodeValue = v.text;
        continue;
      }
      var old = el.attributes;
      for (var j = old.length - 1; j >= 0; j--) {
        var nm = old[j].name;
        if (!(nm in v.attrs)) el.removeAttribute(nm);
      }
      for (var k in v.attrs) if (el.getAttribute(k) !== v.attrs[k]) el.setAttribute(k, v.attrs[k]);
      bindEvents(el, v.on);
      patch(el, v.children);
    }
    while (kids.length > vlist.length) parent.removeChild(parent.lastChild);
  }

  function DCLogic() {
    this.props = {};
    this.state = this.state || {};
  }
  DCLogic.prototype.setState = function (p) {
    if (typeof p === 'function') p = p(this.state, this.props);
    this.state = Object.assign({}, this.state, p);
    this.__schedule();
  };
  DCLogic.prototype.forceUpdate = function () { this.__schedule(); };

  function mount(Component, templateEl, root) {
    var c = new Component();
    var queued = false;
    var render = function () {
      queued = false;
      var vals = c.renderVals();
      patch(root, build(templateEl.content.childNodes, vals, []));
    };
    c.__schedule = function () {
      if (queued) return;
      queued = true;
      requestAnimationFrame(render);
    };
    render();
    if (typeof c.componentDidMount === 'function') c.componentDidMount();
    window.addEventListener('pagehide', function () {
      if (typeof c.componentWillUnmount === 'function') c.componentWillUnmount();
    });
    return c;
  }

  window.DCLogic = DCLogic;
  window.dcLite = { mount: mount };
})();
