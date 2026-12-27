// Use a classic script so the downloaded book also works from file://.
(() => {
  const book = document.querySelector(".bp-textbook");
  if (!book) return;

  function element(tag, text) {
    const node = document.createElement(tag);
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function button(label, action) {
    const control = element("button", label);
    control.type = "button";
    control.className = "bp-figure-button";
    control.addEventListener("click", action);
    return control;
  }

  // Solve a monotone equation in a bounded interval.
  function root(low, high, increasing) {
    for (let i = 0; i < 45; i++) {
      const mid = (low + high) / 2;
      if (increasing(mid) > 0) high = mid;
      else low = mid;
    }
    return (low + high) / 2;
  }

  const slider = (label, value, min, max, step, unit) => ({ label, value, min, max, step, unit });
  const models = {
    binding: {
      title: "Ligand binding",
      x: "Free ligand (µM)",
      y: "Bound complex (µM)",
      xmax: 20,
      ymax: 1,
      controls: [
        slider("Dissociation constant", 2, 0.5, 10, 0.5, "µM"),
        slider("Total protein", 1, 0.2, 1, 0.1, "µM"),
      ],
      compute(k, total) {
        return {
          curve: (x) => (total * x) / (k + x),
          point: k,
          summary: `At ${k} µM free ligand, half the protein is bound (${(total / 2).toFixed(2)} µM complex).`,
        };
      },
    },
    kinetics: {
      title: "Michaelis–Menten kinetics",
      x: "Substrate (µM)",
      y: "Initial rate (µM/s)",
      xmax: 100,
      ymax: 20,
      controls: [
        slider("Michaelis constant", 10, 1, 50, 1, "µM"),
        slider("Maximum rate", 10, 2, 20, 1, "µM/s"),
      ],
      compute(k, v) {
        return {
          curve: (x) => (v * x) / (k + x),
          point: k,
          summary: `At ${k} µM substrate, the rate is ${v / 2} µM/s, half its maximum.`,
        };
      },
    },
    elisa: {
      title: "ELISA response",
      x: "Ligand (nM, log scale)",
      y: "Signal",
      xmax: 4,
      ymax: 2,
      ticks: ["0.01", "0.1", "1", "10", "100"],
      controls: [
        slider("Midpoint", 10, 0.5, 20, 0.5, "nM"),
        slider("Slope factor", 1, 0.5, 4, 0.1, ""),
      ],
      compute(c, b) {
        const curve = (x) => 2 - 1.99 / (1 + (10 ** (x - 2) / c) ** b);
        return {
          curve,
          point: 2 + Math.log10(c),
          summary: `At 1 nM ligand the signal is ${curve(2).toFixed(3)}. The midpoint signal stays at 1.005.`,
        };
      },
    },
    reversible: {
      title: "Reversible reaction",
      x: "Time (s)",
      y: "Concentration (mM)",
      xmax: 2,
      ymax: 10,
      controls: [
        slider("Forward rate constant", 2, 0.5, 10, 0.5, "s⁻¹"),
        slider("Reverse rate constant", 4, 0.5, 10, 0.5, "s⁻¹"),
      ],
      labels: ["Product P", "Reactant A"],
      compute(f, r) {
        const eq = (10 * f) / (f + r);
        const curve = (t) => eq * (1 - Math.exp(-(f + r) * t));
        return {
          curve,
          compare: (t) => 10 - curve(t),
          summary: `At equilibrium, P reaches ${eq.toFixed(2)} mM and A reaches ${(10 - eq).toFixed(2)} mM.`,
        };
      },
    },
    competitive: {
      title: "Competitive inhibition",
      x: "Time (s)",
      y: "Product (µM)",
      xmax: 8,
      ymax: 20,
      controls: [
        slider("Inhibitor", 5, 0, 25, 1, "µM"),
        slider("Inhibition constant", 5, 1, 10, 1, "µM"),
      ],
      labels: ["Selected inhibitor level", "No inhibitor"],
      compute(i, ki) {
        // Integrated Michaelis–Menten, S₀ = 20 µM, Vmax = 10 µM/s, Km = 5 µM.
        const km = 5 * (1 + i / ki);
        const product = (k, t) =>
          t === 0 ? 0 : root(0, 20, (p) => p - k * Math.log1p(-p / 20) - 10 * t);
        return {
          curve: (t) => product(km, t),
          compare: (t) => product(5, t),
          summary: `Initial rate ${(200 / (20 + km)).toFixed(2)} µM/s. Without inhibitor the rate is 8.00 µM/s.`,
        };
      },
    },
  };

  function svgNode(tag, attrs, text) {
    const node = document.createElementNS("http://www.w3.org/2000/svg", tag);
    for (const [key, value] of Object.entries(attrs)) node.setAttribute(key, value);
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function draw(svg, model, result) {
    const width = Math.max(262, svg.clientWidth);
    const bottom = Math.round(Math.min(207, width * 0.48));
    const x = (v) => 40 + ((width - 62) * v) / model.xmax;
    const y = (v) => bottom - ((bottom - 36) * v) / model.ymax;
    svg.setAttribute("viewBox", "0 0 " + width + " " + (bottom + 53));
    svg.replaceChildren();
    function label(value, left, top, anchor) {
      svg.append(svgNode("text", { x: left, y: top, "text-anchor": anchor }, value));
    }
    label(model.y, 4, 16, "start");
    label(model.x, width / 2, bottom + 46, "middle");
    for (let i = 0; i <= 4; i++) {
      const a = (model.xmax * i) / 4,
        b = (model.ymax * i) / 4;
      label(model.ticks?.[i] ?? a, x(a), bottom + 20, "middle");
      label(b, 32, y(b) + 5, "end");
      svg.append(svgNode("line", { x1: 40, x2: x(model.xmax), y1: y(b), y2: y(b), class: "grid" }));
    }
    function plot(fn, kind) {
      const points = Array.from({ length: 201 }, (_, i) => {
        const v = (model.xmax * i) / 200;
        return x(v) + "," + y(fn(v));
      });
      svg.append(svgNode("polyline", { points: points.join(" "), class: kind }));
    }
    if (result.point !== undefined) {
      const px = x(result.point),
        py = y(result.curve(result.point));
      svg.append(
        svgNode("polyline", {
          points: "40," + py + " " + px + "," + py + " " + px + "," + bottom,
          class: "guide",
        }),
      );
      svg.append(svgNode("circle", { cx: px, cy: py, r: 5 }));
    }
    plot(result.curve, "primary");
    if (result.compare) plot(result.compare, "comparison");
  }

  function controls(panel, specs, update) {
    const group = element("div");
    group.className = "bp-parameters";
    const output = element("output");
    const inputs = specs.map((spec) => {
      const label = element("label", spec.label);
      const value = element("span");
      const input = element("input");
      Object.assign(input, {
        type: "range",
        min: spec.min,
        max: spec.max,
        step: spec.step,
        value: spec.value,
      });
      input.setAttribute("aria-label", spec.label);
      input.addEventListener("input", refresh);
      label.append(value, input);
      group.append(label);
      return { input, value, spec };
    });
    function refresh() {
      const values = inputs.map(({ input, value, spec }) => {
        value.textContent =
          (spec.step === 0.01 ? input.valueAsNumber.toFixed(2) : input.value) + " " + spec.unit;
        input.setAttribute("aria-valuetext", value.textContent);
        return input.valueAsNumber;
      });
      output.textContent = update(...values);
    }
    const reset = button("Reset", () => {
      for (const { input, spec } of inputs) input.value = spec.value;
      refresh();
    });
    const footer = element("div");
    footer.className = "bp-result";
    footer.append(output, reset);
    panel.append(group, footer);
    refresh();
  }

  for (const source of book.querySelectorAll("p[data-curve]")) {
    const model = models[source.dataset.curve];
    if (!model) continue;
    const panel = element("figure");
    panel.className = "bp-plot";
    panel.setAttribute("aria-label", model.title);
    const svg = svgNode("svg", { role: "img", "aria-label": model.title });
    panel.append(svg);
    if (model.labels) {
      const legend = element("div");
      legend.className = "bp-legend";
      for (const label of model.labels) legend.append(element("span", label));
      panel.append(legend);
    }
    let result;
    controls(panel, model.controls, (...values) => {
      result = model.compute(...values);
      draw(svg, model, result);
      return result.summary;
    });
    if (source.querySelector("img")) {
      panel.id = source.id;
      source.removeAttribute("id");
    }
    source.after(panel);
    // Ignore height changes caused by the new graph or a wrapping readout.
    let width;
    new ResizeObserver(([entry]) => {
      if (entry.contentRect.width === width) return;
      width = entry.contentRect.width;
      requestAnimationFrame(() => draw(svg, model, result));
    }).observe(panel);
  }

  // Mark the calculated pH on the original graph. Coordinates follow titration.svg.
  const acid = book.querySelector("p#titration[data-play]");
  if (acid) {
    const frame = element("span");
    frame.className = "bp-titration";
    const point = element("span");
    acid.prepend(frame);
    frame.append(acid.querySelector("img"), point);
    const panel = element("div");
    panel.className = "bp-plot";
    controls(panel, [slider("NaOH added", 0.5, 0, 1.2, 0.01, "equiv.")], (dose) => {
      const ka = 10 ** -4.76,
        acidTotal = 0.1 / (1 + dose);
      const ph = root(0, 14, (p) => {
        const h = 10 ** -p;
        return 1e-14 / h + (acidTotal * ka) / (ka + h) - h - acidTotal * dose;
      });
      point.style.left = ((58 + (443 * dose) / 1.2) / 540) * 100 + "%";
      point.style.top = ((305 - (ph - 2) * 25.8) / 365) * 100 + "%";
      return "pH " + ph.toFixed(2);
    });
    acid.after(panel);
  }
  // Keep the original still and link for print and for readers without scripting.
  for (const figure of book.querySelectorAll("p[data-play]")) {
    const still = figure.querySelector("img");
    const link = figure.nextElementSibling?.querySelector("a.bp-animation");
    const name = figure.dataset.play;
    const animated = still.cloneNode();
    animated.removeAttribute("loading");
    const url = link?.href ?? still.src + "#play";
    const play = button("", () => {
      if (animated.isConnected) stop();
      else {
        animated.src = url;
        still.after(animated);
        setLabel("Stop");
        if (!link) timer = setTimeout(stop, Number(figure.dataset.duration));
      }
    });
    function setLabel(action) {
      play.textContent = action;
      play.ariaLabel = action + " " + name;
    }
    setLabel("Play");
    let timer;
    function stop() {
      clearTimeout(timer);
      animated.remove();
      animated.removeAttribute("src");
      setLabel("Play");
    }
    animated.className = "bp-playing";
    animated.addEventListener("error", () => {
      stop();
      play.replaceWith(link ?? element("span", "Animation unavailable"));
    });
    if (link) link.replaceWith(play);
    else figure.append(play);
  }
})();
