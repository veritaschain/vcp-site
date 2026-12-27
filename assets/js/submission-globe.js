import {geoOrthographic, geoPath, geoGraticule, feature} from '../vendor/globe-geo.min.js';

// Only the public submission directory supplies the highlighting and the labels.
const figure = document.querySelector('.outreach');
const canvas = figure.querySelector('canvas');
const ctx = canvas.getContext('2d');
const gesture = figure.querySelector('.outreach-gesture');
const toggle = gesture.querySelector('button');
const label = figure.querySelector('.outreach-label');
const language = document.documentElement.lang.split('-')[0];
const reduce = matchMedia('(prefers-reduced-motion: reduce)');
const limit = (n, min, max) => Math.max(min, Math.min(n, max));

function mount({world, markers, records}) {
  if (!ctx || Object.keys(records).length !== Number(figure.dataset.count)) throw Error('Globe unavailable');
  // Localize labels only. The published directory remains the source of
  // country codes, inclusion, and VAP/VCP attribution.
  if (['ko', 'fr', 'es'].includes(language) && typeof Intl.DisplayNames === 'function') {
    const names = new Intl.DisplayNames([language], { type: 'region', fallback: 'none' });
    for (const [code, item] of Object.entries(records)) {
      if (/^[A-Z]{2}$/.test(code)) item[language] = names.of(code) || item.en;
    }
  }
  const countries = feature(world, world.objects.land).features;
  const points = Object.entries(markers);
  const projection = geoOrthographic().precision(0.45);
  const path = geoPath(projection, ctx);
  const grid = geoGraticule().step([15, 15])();
  const origin = [26, 28];
  let [lon, lat] = origin;
  let size, radius, center, ratio;
  let drag, hit, speed = 0, spinning = !reduce.matches;
  let visible = false, frame = 0, previous = 0, resumeTimer = 0;

  function draw() {
    projection.rotate([-lon, -lat]);
    ctx.clearRect(0, 0, size, size);
    ctx.save();
    ctx.beginPath();
    ctx.arc(center, center, radius, 0, 2 * Math.PI);
    ctx.clip();

    const light = ctx.createRadialGradient(size * .33, size * .23, 0, center, center, radius);
    light.addColorStop(0, '#4783c8');
    light.addColorStop(.48, '#25548c');
    light.addColorStop(.93, '#0a2449');
    light.addColorStop(1, '#144881');
    ctx.fillStyle = light;
    ctx.fillRect(0, 0, size, size);
    ctx.strokeStyle = 'rgba(195,225,255,.28)';
    ctx.lineWidth = .65;
    ctx.beginPath();
    path(grid);
    ctx.stroke();

    let over;
    ctx.lineJoin = 'round';
    ctx.lineWidth = Math.max(.55, size * .00155);
    for (const country of countries) {
      const entry = records[country.id];
      ctx.beginPath();
      path(country);
      const hover = hit && entry && ctx.isPointInPath(hit.x * ratio, hit.y * ratio);
      if (hover) over = entry;
      ctx.fillStyle = hover ? '#ff7662' : entry ? '#f1283b' : '#ccdaed';
      ctx.fill();
      ctx.strokeStyle = entry ? 'rgba(255,242,240,.85)' : 'rgba(80,114,155,.62)';
      ctx.stroke();
    }

    // Project tiny destinations separately, clipping points on the far side.
    const markerRadius = Math.max(1.65, radius * .009);
    // On narrow screens a marker's invisible touch padding can cover a
    // neighbouring country. Prefer the polygon unless the visible dot is hit.
    let nearest = over ? markerRadius : 3.5;
    const dots = [];
    const stream = projection.stream({point: (x, y) => dots.push([x, y])});
    for (const [id, [x, y]] of points) {
      stream.point(x, y);
      if (!dots.length) continue;
      const [px, py] = dots.pop();
      ctx.beginPath();
      ctx.arc(px, py, markerRadius, 0, 2 * Math.PI);
      ctx.fillStyle = '#f1283b';
      ctx.fill();
      ctx.strokeStyle = '#fff';
      ctx.stroke();
      if (hit) {
        const distance = Math.hypot(px - hit.x, py - hit.y);
        if (distance < nearest) {
          nearest = distance;
          over = records[id];
        }
      }
    }

    const shade = ctx.createRadialGradient(size * .38, size * .29, radius * .07, center, center, radius);
    shade.addColorStop(0, 'rgba(255,255,255,.18)');
    shade.addColorStop(.5, 'rgba(255,255,255,0)');
    shade.addColorStop(.9, 'rgba(1,14,50,.34)');
    shade.addColorStop(.98, 'rgba(66,154,255,.13)');
    shade.addColorStop(1, 'rgba(175,222,255,.85)');
    ctx.fillStyle = shade;
    ctx.fillRect(0, 0, size, size);
    ctx.restore();

    label.hidden = !over;
    if (over) {
      label.textContent = (over[language] || over.en) + ' · ' + over.kind;
      const inset = label.offsetWidth / 2;
      label.style.left = limit(hit.x, inset, size - inset) + 'px';
      label.style.top = (hit.y > 65 ? hit.y - label.offsetHeight - 17 : hit.y + 20) + 'px';
    }
  }

  function resize() {
    // The menu can temporarily collapse the hero during a layout change.
    const width = canvas.getBoundingClientRect().width;
    size = width >= 4 ? width : 0;
    if (!size) {
      clearGesture();
      return;
    }
    canvas.width = canvas.height = Math.round(size * Math.min(devicePixelRatio || 1, 2));
    center = size / 2;
    radius = center - 1;
    ratio = canvas.width / size;
    ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
    projection.scale(radius).translate([center, center]);
    hit = null;
    draw();
    requestFrame();
  }

  function requestFrame() {
    if (!frame && visible && !document.hidden && size) frame = requestAnimationFrame(tick);
  }

  function tick(now) {
    frame = 0;
    if (!visible || document.hidden || !size) return;
    const dt = Math.min(50, now - previous);
    const canSpin = spinning && !drag && !hit && !resumeTimer;
    const auto = canSpin && !speed;
    // Idle rotation needs fewer repaints than direct manipulation.
    if (auto && dt < 32) return requestFrame();
    previous = now;
    if (auto) lon += dt * .004;
    if (speed) {
      lon += speed * dt;
      speed *= Math.exp(-dt / 240);
      if (Math.abs(speed) < .003) speed = 0;
    }
    draw();
    if (canSpin || speed) requestFrame();
  }

  function clearGesture() {
    clearTimeout(resumeTimer);
    resumeTimer = 0;
    drag = hit = null;
    speed = 0;
  }

  function setSpin(enabled) {
    clearGesture();
    spinning = enabled;
    toggle.dataset.spinning = String(enabled);
    const title = enabled ? toggle.dataset.pause : toggle.dataset.play;
    toggle.setAttribute('aria-label', title);
    toggle.title = title;
    requestFrame();
  }

  function position(e) {
    const {left, top} = canvas.getBoundingClientRect();
    return {x:e.clientX - left, y:e.clientY - top};
  }

  canvas.addEventListener('pointerdown', e => {
    if (!e.isPrimary || e.button !== 0 || !size) return;
    // A new primary touch supersedes any drag whose end was lost during a system gesture.
    clearGesture();
    try {
      canvas.setPointerCapture(e.pointerId);
    } catch {
      // The window listeners below also handle a pointer without capture.
    }
    drag = {id:e.pointerId, x:e.clientX, y:e.clientY, lon, t:e.timeStamp, last:e.clientX, moved:false, velocity:0};
    requestFrame();
  });
  canvas.addEventListener('pointermove', e => {
    if (drag || e.pointerType !== 'mouse') return;
    clearGesture();
    hit = position(e);
    requestFrame();
  });
  window.addEventListener('pointermove', e => {
    if (!drag || drag.id !== e.pointerId || !size) return;
    const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
    if (!drag.moved && Math.hypot(dx, dy) < 4) return;
    drag.moved = true;
    const scale = 160 / size;
    lon = drag.lon - dx * scale;
    // Discard overshoot at a pole so reversing the same swipe moves immediately.
    lat = limit(lat + dy * scale, -90, 90);
    drag.y = e.clientY;
    const v = (drag.last - e.clientX) * scale / Math.max(8, e.timeStamp - drag.t);
    drag.velocity = limit((drag.velocity + v) / 2, -.42, .42);
    drag.last = e.clientX;
    drag.t = e.timeStamp;
    requestFrame();
  }, {capture:true, passive:true});

  function release(e) {
    if (!drag || drag.id !== e.pointerId) return;
    if (e.type === 'pointerup') {
      if (!drag.moved) hit = position(e);
      else if (!reduce.matches && e.timeStamp - drag.t < 90) speed = drag.velocity;
      // A swipe suspends autoplay briefly. A tap leaves longer to read the country label.
      // Only the controls and motion preferences change the persistent play state.
      if (spinning) {
        resumeTimer = setTimeout(() => {
          resumeTimer = 0;
          hit = null;
          requestFrame();
        }, drag.moved ? 1200 : 2200);
      }
    }
    drag = null;
    requestFrame();
  }
  for (const type of ['pointerup','pointercancel']) window.addEventListener(type, release, true);
  canvas.addEventListener('lostpointercapture', release);
  canvas.addEventListener('pointerleave', e => {
    if (e.pointerType === 'mouse') {
      hit = null;
      requestFrame();
    }
  });
  canvas.addEventListener('keydown', e => {
    if (e.altKey || e.metaKey || e.ctrlKey) return;
    switch (e.key) {
      case 'ArrowLeft': lon -= 15; break;
      case 'ArrowRight': lon += 15; break;
      case 'ArrowUp': lat = Math.min(90, lat + 15); break;
      case 'ArrowDown': lat = Math.max(-90, lat - 15); break;
      case 'Home': [lon, lat] = origin; break;
      default: return;
    }
    e.preventDefault();
    setSpin(false);
  });
  toggle.addEventListener('click', () => setSpin(!spinning));
  reduce.addEventListener('change', () => setSpin(false));

  function resetInteraction() {
    clearGesture();
    cancelAnimationFrame(frame);
    frame = 0;
    requestFrame();
  }
  window.addEventListener('blur', resetInteraction);
  window.addEventListener('pageshow', resetInteraction);
  document.addEventListener('visibilitychange', resetInteraction);
  new IntersectionObserver(entries => {
    visible = entries[entries.length - 1].isIntersecting;
    if (visible) requestFrame();
    else resetInteraction();
  }).observe(canvas);
  canvas.hidden = false;
  canvas.tabIndex = 0;
  resize();
  new ResizeObserver(resize).observe(canvas);
  gesture.hidden = false;
  setSpin(spinning);
}

fetch('/assets/maps/submissions-20261227.json')
  .then(response => response.json())
  .then(mount)
  .catch(() => {
    canvas.hidden = gesture.hidden = true;
    // Retain the server-rendered count and direct link to all localised entries.
    figure.classList.add('outreach-unavailable');
  });
