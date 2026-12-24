(() => {
  const image = document.querySelector('#sample-image');
  const canvas = document.querySelector('#processed-image');
  const comparison = document.querySelector('.comparison');
  const divider = document.querySelector('.comparison-divider');
  const options = document.querySelector('.mode-options');
  const range = document.querySelector('#comparison-range');
  const output = document.querySelector('#comparison-value');
  const caption = document.querySelector('#comparison-caption');
  const status = document.querySelector('#demo-status');
  const reset = document.querySelector('#reset-demo');
  const context = canvas.getContext('2d');
  let mode = 'edges';
  let grayscale, edges;

  function compare() {
    comparison.style.setProperty('--split', `${range.value}%`);
    output.value = mode === 'original' ? 'Original image' : `${range.value}% original`;
    range.setAttribute('aria-valuetext', `${range.value}% original, ${100 - Number(range.value)}% ${mode}`);
  }
  function render() {
    const original = mode === 'original';
    canvas.hidden = original;
    comparison.classList.toggle('interactive', !original);
    divider.hidden = original;
    range.disabled = original;
    if (!original) context.putImageData(mode === 'edges' ? edges : grayscale, 0, 0);
    caption.textContent = original ? 'Original · AI-generated still life' : `Original on the left · ${mode === 'edges' ? 'Sobel edges' : 'grayscale'} on the right`;
    status.textContent = mode === 'edges' ? 'Sobel highlights changes in brightness to reveal edges.' : mode === 'grayscale' ? 'Grayscale keeps brightness and removes colour.' : 'Original sample, without processing.';
    compare();
  }
  function fail() {
    status.textContent = 'The interactive preview could not load. Please reload to try again.';
    caption.textContent = 'Sample image · Interactive processing unavailable';
  }
  function initialise() {
    try {
      if (!context || !image.naturalWidth) throw new Error('Image unavailable');
      const { width: w, height: h } = canvas;
      context.drawImage(image, 0, 0, w, h);
      const source = context.getImageData(0, 0, w, h);
      grayscale = context.createImageData(w, h);
      edges = context.createImageData(w, h);
      const luminance = new Float32Array(w * h);
      for (let i = 0; i < luminance.length; i++) {
        const n = i * 4;
        const y = .2126 * source.data[n] + .7152 * source.data[n + 1] + .0722 * source.data[n + 2];
        luminance[i] = y;
        grayscale.data[n] = grayscale.data[n + 1] = grayscale.data[n + 2] = y;
        grayscale.data[n + 3] = edges.data[n + 3] = 255;
      }
      // A small Gaussian blur suppresses texture noise before the Sobel operator.
      const blur = luminance.slice();
      for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) {
        const i = y * w + x;
        blur[i] = (luminance[i-w-1] + 2*luminance[i-w] + luminance[i-w+1] + 2*luminance[i-1] + 4*luminance[i] + 2*luminance[i+1] + luminance[i+w-1] + 2*luminance[i+w] + luminance[i+w+1]) / 16;
      }
      for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) {
        const i = y*w+x;
        const gx = -blur[i-w-1] + blur[i-w+1] - 2*blur[i-1] + 2*blur[i+1] - blur[i+w-1] + blur[i+w+1];
        const gy = -blur[i-w-1] - 2*blur[i-w] - blur[i-w+1] + blur[i+w-1] + 2*blur[i+w] + blur[i+w+1];
        const magnitude = Math.hypot(gx, gy);
        const value = magnitude < 18 ? 0 : Math.min(255, magnitude * 3);
        edges.data[i*4] = edges.data[i*4+1] = edges.data[i*4+2] = value;
      }
      options.disabled = false;
      reset.disabled = false;
      options.addEventListener('change', event => {
        mode = event.target.value;
        render();
      });
      range.addEventListener('input', compare);
      let dragId = null;
      function drag(event) {
        const box = comparison.getBoundingClientRect();
        range.value = String(Math.round(Math.max(0, Math.min(100, (event.clientX - box.left) / box.width * 100))));
        compare();
      }
      comparison.addEventListener('pointerdown', event => {
        if (mode === 'original' || event.button !== 0) return;
        dragId = event.pointerId;
        comparison.setPointerCapture(dragId);
        drag(event);
      });
      comparison.addEventListener('pointermove', event => {
        if (event.pointerId === dragId) drag(event);
      });
      const endDrag = () => { dragId = null; };
      comparison.addEventListener('pointerup', endDrag);
      comparison.addEventListener('pointercancel', endDrag);
      comparison.addEventListener('lostpointercapture', endDrag);
      reset.addEventListener('click', () => {
        mode = 'edges'; range.value = '50';
        options.querySelector('[value="edges"]').checked = true;
        render();
      });
      render();
    } catch { fail(); }
  }
  if (image.complete) initialise();
  else { image.addEventListener('load', initialise, { once: true }); image.addEventListener('error', fail, { once: true }); }
})();
