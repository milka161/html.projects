const repo = "milka161/just_art";
const wall = document.getElementById("wall");
const viewer = document.getElementById("viewer");
const big = document.getElementById("big");

// only used when github does not answer
const known = ["Antifa area.jpg", "antifa_puma.jpg", "cat_heart.gif", "hand_marlb.png", "Miku.jpg", "my_first_drawing_on_xppen_tablet.jpeg"];

let files = [];
let current = 0;

async function getFiles() {
  try {
    const answer = await fetch("https://api.github.com/repos/" + repo + "/contents/");
    if (!answer.ok) return known;
    const list = await answer.json();
    return list.map(file => file.name).filter(name => /\.(png|jpe?g|gif|webp|svg)$/i.test(name));
  } catch {
    return known;
  }
}

function link(file) {
  return "https://raw.githubusercontent.com/" + repo + "/main/" + encodeURIComponent(file);
}

function title(file) {
  return file.replace(/\.[^.]+$/, "").replace(/[_-]+/g, " ");
}

function load(img, file) {
  img.onload = () => img.classList.toggle("pixel", img.naturalWidth < 200);
  img.src = link(file);
  img.alt = title(file);
}

function show(number) {
  current = (number + files.length) % files.length;
  load(big, files[current]);
  document.getElementById("name").textContent = title(files[current]);
  if (!viewer.open) viewer.showModal();
}

getFiles().then(list => {
  files = list.sort((a, b) => a.localeCompare(b, "en", { sensitivity: "base" }));
  files.forEach((file, i) => {
    const button = document.createElement("button");
    const img = document.createElement("img");
    const name = document.createElement("span");
    button.className = "picture";
    name.textContent = title(file);
    load(img, file);
    button.onclick = () => show(i);
    button.append(img, name);
    wall.append(button);
  });
});

document.getElementById("back").onclick = () => show(current - 1);
document.getElementById("next").onclick = () => show(current + 1);
document.getElementById("close").onclick = () => viewer.close();

viewer.addEventListener("keydown", event => {
  if (event.key === "ArrowLeft") show(current - 1);
  if (event.key === "ArrowRight") show(current + 1);
});
