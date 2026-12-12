import { PALETTES, buildPattern, renderGrid, createSvg } from "./renderer.js";

const textInput = document.querySelector("#graph-text");
const paletteInput = document.querySelector("#palette");
const sizeInput = document.querySelector("#cell-size");
const sizeOutput = document.querySelector("#cell-size-value");
const countOutput = document.querySelector("#char-count");
const graphElement = document.querySelector("#graph");
const pixelCount = document.querySelector("#pixel-count");

let currentGrid = buildPattern(textInput.value);

function update() {
  const value = textInput.value.toUpperCase().replace(/[^A-Z0-9 ._!?-]/g, "").slice(0, 8);
  if (textInput.value !== value) textInput.value = value;
  countOutput.textContent = `${value.length} / 8`;
  currentGrid = buildPattern(value);
  const active = renderGrid(currentGrid, graphElement);
  pixelCount.textContent = `${active} highlighted cells`;

  const palette = PALETTES[paletteInput.value] || PALETTES.purple;
  palette.forEach((color, index) => {
    document.documentElement.style.setProperty(`--level-${index}`, color);
  });
  const size = Number(sizeInput.value);
  document.documentElement.style.setProperty("--cell-size", `${size}px`);
  sizeOutput.textContent = `${size} px`;
  graphElement.setAttribute("aria-label", `Custom graph preview for ${value || "empty text"}`);
}

function download(filename, blob) {
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = filename;
  document.body.append(link);
  link.click();
  link.remove();
  window.setTimeout(() => URL.revokeObjectURL(url), 1000);
}

function currentSvg() {
  const palette = PALETTES[paletteInput.value] || PALETTES.purple;
  return createSvg(currentGrid, palette, 11, 3);
}

textInput.addEventListener("input", update);
paletteInput.addEventListener("change", update);
sizeInput.addEventListener("input", update);

document.querySelector("#download-svg").addEventListener("click", () => {
  const blob = new Blob([currentSvg()], { type: "image/svg+xml;charset=utf-8" });
  download("customgraph-artwork.svg", blob);
});

document.querySelector("#download-png").addEventListener("click", () => {
  const svg = currentSvg();
  const svgBlob = new Blob([svg], { type: "image/svg+xml;charset=utf-8" });
  const url = URL.createObjectURL(svgBlob);
  const image = new Image();
  image.onload = () => {
    const canvas = document.createElement("canvas");
    canvas.width = image.naturalWidth * 2;
    canvas.height = image.naturalHeight * 2;
    const context = canvas.getContext("2d");
    context.scale(2, 2);
    context.drawImage(image, 0, 0);
    canvas.toBlob(blob => {
      if (blob) download("customgraph-artwork.png", blob);
      URL.revokeObjectURL(url);
    }, "image/png");
  };
  image.onerror = () => URL.revokeObjectURL(url);
  image.src = url;
});

document.querySelector("#reset").addEventListener("click", () => {
  textInput.value = "HELLO";
  paletteInput.value = "purple";
  sizeInput.value = "11";
  update();
});

update();
