// What should be shown stands in the address: ?band=korn or ?letter=K or ?country=Sweden or ?search=doom
let address = new URLSearchParams(location.search);
let content = document.getElementById("content");

// "Type O Negative" becomes "type-o-negative". The pictures use the same name.
function short(name) {
  return name.toLowerCase().replace("þ", "th").replace("'", "").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
}

// Signs like < would break the page, so they are swapped first
function safe(text) {
  return text.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");
}

function status(band) {
  return band.active ? `<span class="active">active</span>` : `<span class="ended">split up</span>`;
}

// Looks for img/korn-logo.png, then .jpg and so on. Without a picture nothing is shown.
function picture(id, file, place) {
  let endings = ["png", "jpg", "jpeg", "webp", "gif"];
  let img = new Image();
  img.id = id;
  img.alt = "";
  img.onload = () => place.prepend(img);
  img.onerror = () => { if (endings.length) img.src = `img/${file}.${endings.shift()}`; };
  img.onerror();
}

// The table with many bands
function showList(title, list) {
  document.title = title + " - metal archive";
  let rows = "";
  for (let band of list) {
    rows += `<tr>
      <td><a href="?band=${short(band.name)}">${safe(band.name)}</a></td>
      <td>${band.country}</td>
      <td class="genre">${band.genre}</td>
      <td>${status(band)}</td>
    </tr>`;
  }
  content.innerHTML = `<h2>${safe(title)}</h2>
    <p>${list.length} ${list.length == 1 ? "band" : "bands"}</p>
    <table id="list"><tr><th>Band</th><th>Country</th><th class="genre">Genre</th><th>Status</th></tr>${rows}</table>`;
}

// The page of one band
function showBand(band) {
  document.title = band.name + " - metal archive";
  let albums = "";
  for (let album of band.albums) {
    albums += `<tr><td>${safe(album[0])}</td><td>${album[1]}</td></tr>`;
  }
  content.innerHTML = `<h2>${safe(band.name)}</h2>
    <div id="band">
      <table>
        <tr><th>From</th><td>${band.city}, <a href="?country=${band.country}">${band.country}</a></td></tr>
        <tr><th>Genre</th><td>${band.genre}</td></tr>
        <tr><th>Years</th><td>${band.years}</td></tr>
        <tr><th>Status</th><td>${status(band)}</td></tr>
        ${band.members ? `<tr><th>Members</th><td>${safe(band.members)}</td></tr>` : ""}
      </table>
      <div id="photo-place"></div>
    </div>
    <h3>Albums</h3>
    <table><tr><th>Title</th><th>Year</th></tr>${albums}</table>`;
  picture("logo", short(band.name) + "-logo", content);
  picture("photo", short(band.name) + "-band", document.getElementById("photo-place"));
}

// A to Z at the top, letters without a band are gray
bands.sort((a, b) => a.name.localeCompare(b.name));
let letters = "";
for (let letter of "ABCDEFGHIJKLMNOPQRSTUVWXYZ") {
  let found = bands.some(band => band.name[0] == letter);
  let here = address.get("letter") == letter ? "here" : "";
  letters += found ? `<a class="${here}" href="?letter=${letter}">${letter}</a> ` : `<span>${letter}</span> `;
}
document.getElementById("letters").innerHTML = letters;

// The countries in the menu, each one only once
let countries = [...new Set(bands.map(band => band.country))].sort();
document.getElementById("countries").innerHTML = countries.map(c => `<a href="?country=${c}">${c}</a>`).join("");

// Now look at the address and show the right thing
if (address.has("random")) {
  let band = bands[Math.floor(Math.random() * bands.length)];
  location.replace("?band=" + short(band.name));
} else if (address.has("band")) {
  let band = bands.find(band => short(band.name) == address.get("band"));
  if (band) showBand(band);
  else content.innerHTML = "<h2>Band not found</h2>";
} else if (address.has("letter")) {
  showList(address.get("letter"), bands.filter(band => band.name[0] == address.get("letter")));
} else if (address.has("country")) {
  showList(address.get("country"), bands.filter(band => band.country == address.get("country")));
} else if (address.get("search")) {
  let word = address.get("search").toLowerCase();
  showList("Search: " + address.get("search"), bands.filter(band => Object.values(band).join(" ").toLowerCase().includes(word)));
} else {
  showList("All bands", bands);
}
