const modes = [
  {
    name: "Product to Model",
    tag: "Fashion ecommerce",
    description:
      "Place garments, shoes, bags, or accessories on a consistent AI model preset.",
  },
  {
    name: "Lifestyle with Model",
    tag: "Campaign visuals",
    description:
      "Generate model images in realistic scenes for ads, storefronts, and social content.",
  },
  {
    name: "Product Staging",
    tag: "Marketplace listings",
    description:
      "Create polished product compositions on clean surfaces and branded environments.",
  },
  {
    name: "AI Edit",
    tag: "Post production",
    description:
      "Upscale, refine, remove background, and prepare generated images for publishing.",
  },
  {
    name: "Image to Video",
    tag: "Short motion",
    description:
      "Turn approved campaign images into short motion assets for product launches.",
  },
  {
    name: "Gallery",
    tag: "Asset library",
    description:
      "Store generated assets, review history, and reuse previous outputs across workflows.",
  },
];

const modeGrid = document.querySelector("#modeGrid");

modes.forEach((mode) => {
  const card = document.createElement("article");
  card.className = "mode-card";
  card.innerHTML = `
    <span>${mode.tag}</span>
    <h3>${mode.name}</h3>
    <p>${mode.description}</p>
  `;
  modeGrid.appendChild(card);
});

const simulateButton = document.querySelector("#simulateButton");
const generationStatus = document.querySelector("#generationStatus");

simulateButton.addEventListener("click", () => {
  const states = ["Validating upload", "Queuing generation", "Rendering preview", "Saved to gallery"];
  let index = 0;
  generationStatus.textContent = states[index];
  simulateButton.disabled = true;

  const timer = window.setInterval(() => {
    index += 1;
    generationStatus.textContent = states[index] || "Ready";

    if (index >= states.length - 1) {
      window.clearInterval(timer);
      simulateButton.disabled = false;
    }
  }, 650);
});
