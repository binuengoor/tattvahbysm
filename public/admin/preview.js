// Shows a piece in its gold arch, as on the site, while it is being written in the editor.
(() => {
  const look = new URL('look/', document.baseURI).href;
  const { CMS, h, createClass } = window;
  CMS.registerPreviewStyle(new URL('preview.css', document.baseURI).href, { collections: ['pieces'] });
  CMS.registerPreviewTemplate('pieces', createClass({
    render() {
      const get = (k) => this.props.entry.getIn(['data', k]);
      const list = (k) => { const v = get(k); return v ? (v.toJS ? v.toJS() : [...v]).filter(Boolean) : []; };
      const src = (path) => (path ? this.props.getAsset(path)?.url : undefined);
      const photo = src(get('photo'));
      return h('div', { className: 'p' },
        h('div', { className: 'arch' }, h('div', { className: 'win' }, photo ? h('img', { src: photo, alt: '' }) : null), h('img', { src: `${look}arch.svg`, alt: '' })),
        h('div', { className: 'd' }),
        h('h1', {}, get('name') || 'Name of the piece'),
        h('p', { className: 's' }, get('availability') || ''),
        h('div', { className: 't' },
          ...String(get('description') || '').split('\n').filter((x) => x.trim()).map((x, i) => h('p', { key: i }, x)),
          h('ul', {}, ...list('details').map((x, i) => h('li', { key: i }, x)))),
        h('div', { className: 'c' }, ...list('closeups').map((x, i) => h('img', { key: i, src: src(x), alt: '' }))));
    },
  }));
})();
