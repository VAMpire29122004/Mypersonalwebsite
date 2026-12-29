// List the files you put in assets/sidebar_bg
const PHOTOS = ["1.jpg","2.jpg","3.jpg"];
const side = document.getElementById("side");
let n = 0;
const show = () => side.style.setProperty("--bg", `url("assets/sidebar_bg/${PHOTOS[n++ % PHOTOS.length]}")`);
show(); setInterval(show, 3000);
if (innerWidth <= 700) document.body.classList.add("closed");
document.getElementById("toggle").onclick = () => document.body.classList.toggle("closed");

const app = s => `https://${s}.streamlit.app`;
const DATA = {
 research: [
  ["bsfl","Microplastic Fibers in Black Soldier Fly Larvae Meal","Are microplastics carried into larvae meal when larvae are reared on municipal wet waste? Digestion, sieving and microscopy.",["Microplastics","Microscopy"],"https://doi.org/10.36664/bt/2026/v72i1/173238","Published, 2026"],
  ["phb","Kafirin in PHB Blends","Blending sorghum prolamin (kafirin) into poly(3-hydroxybutyrate) to study thermo-mechanical behaviour.",["Biopolymers","Extrusion"],"","Manuscript in preparation"],
  ["cpib","ML for CPIB Grades","Forward mapping and inverse parameter optimisation at Kothari Petrochemicals. Details are under NDA.",["Machine learning","Process modeling"],"","Industrial internship, 2026"]],
 personal: [
  ["digits","ICTM-Digits","13 models read digits that visitors draw, showing the gap between benchmark and real-world accuracy.",["Machine learning"],app("ictm-digits-overview")],
  ["openftir","OpenFTIR","Rule-based FTIR analysis with baseline correction, deconvolution and publication-ready plots.",["Spectroscopy","Automation"],app("openftir")],
  ["poliml","PoliML","Predicting polymer properties from SMILES and BigSMILES. Ongoing.",["Polymers","Machine learning"],app("poliml")],
  ["doe","Design of Experiments, visualised","Compares face-centred CCD and D-optimal designs using data from Romano et al. (2025).",["DoE"],app("dae-cat3-dashboard")],
  ["micro","Micro-Particle Classifier","A CNN that separates microplastic fragments from fibers, trained on the Lee et al. (2024) dataset.",["Microplastics","Machine learning"],app("map1603-23pol110-q2")],
  ["pdc","Fractional Distillation Column Design","Packed column design for waste plastic pyrolysis oil. Estimates, not yet calibrated against a column.",["Process modeling"],app("pyrolysis-pdc-design")],
  ["sn7","Building Footprint Detection, SN7","U-Net building segmentation and urban growth tracking in satellite imagery.",["Machine learning","Geospatial"],app("sn7buildingdetection")]]
};

DATA.featured = ["openftir","pdc","digits"].map(id => DATA.personal.find(p => p[0] === id));

const tiles = document.getElementById("tiles");
if (tiles) {
  const list = DATA[tiles.dataset.set], filters = document.getElementById("filters");
  const draw = tag => {
    tiles.innerHTML = list.filter(p => tag === "All" || p[3].includes(tag)).map(([id,title,text,tags,url,status]) =>
      `<article><img src="assets/covers/${id}.jpg" alt="" onerror="this.remove()"><h3>${title}</h3>
      ${status ? `<p><b>${status}</b></p>` : ""}<p>${text}</p><p><i>${tags.join(", ")}</i></p>
      ${url ? `<a href="${url}">${status ? "Read the paper" : "Open live app (may take a minute to wake)"}</a>` : ""}</article>`).join("");
    [...(filters?.children || [])].forEach(b => b.setAttribute("aria-pressed", b.textContent === tag));
  };
  if (filters) ["All", ...new Set(list.flatMap(p => p[3]))].forEach(t => {
    const b = document.createElement("button"); b.textContent = t; b.onclick = () => draw(t); filters.append(b);
  });
  draw("All");
}
