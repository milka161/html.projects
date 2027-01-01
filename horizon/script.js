const records = [
  {
    title: "This Is What the Edge of Your Seat Was Made For",
    facts: "EP, 2004",
    color: "#ff2e93",
    cover: "edge.svg",
    text: "The very first release. Four songs, recorded in the same year the band started.",
    songs: ["RE: They Have No Reflections", "Who Wants Flowers When You're Dead? Nobody", "Rawwwrr!", "Traitors Never Play Hang-Man"]
  },
  {
    title: "Count Your Blessings",
    facts: "Debut album, 30 October 2006",
    color: "#e0202b",
    cover: "blessings.svg",
    text: "Pure deathcore. The band wanted it to be as heavy and brutal as possible. In 2026 they recorded it again for its 20th birthday.",
    songs: ["Pray for Plagues", "Tell Slater Not to Wash His Dick", "For Stevie Wonder's Eyes Only (Braille)", "A Lot Like Vegas", "Black & Blue", "Slow Dance", "Liquor & Love Lost", "(I Used to Make Out With) Medusa", "Fifteen Fathoms, Counting", "Off the Heezay"]
  },
  {
    title: "There Is a Hell, Believe Me I've Seen It. There Is a Heaven, Let's Keep It a Secret.",
    facts: "Third album, 4 October 2010",
    color: "#7fc4e8",
    cover: "hell.svg",
    text: "Metalcore with choirs, strings and electronics. It went to number one in Australia.",
    songs: ["Crucify Me", "Anthem", "It Never Ends", "Fuck", "Don't Go", "Home Sweet Hole", "Alligator Blood", "Visions", "Blacklist", "Memorial", "Blessed with a Curse", "The Fox and the Wolf"]
  }
];

const list = document.getElementById("records");
const vinyl = document.getElementById("vinyl");

function showStars(record) {
  const box = document.getElementById("stars");
  const key = "horizon:" + record.cover;
  const rating = Number(localStorage.getItem(key) || 0);
  box.innerHTML = "";
  for (let i = 1; i <= 5; i++) {
    const star = document.createElement("button");
    star.textContent = "★";
    star.ariaLabel = i + " of 5 stars";
    star.className = i <= rating ? "on" : "";
    star.onclick = () => {
      localStorage.setItem(key, rating === i ? 0 : i);
      showStars(record);
    };
    box.append(star);
  }
}

function show(number) {
  const record = records[number];
  document.body.style.setProperty("--main", record.color);
  document.getElementById("label").src = record.cover;
  document.getElementById("title").textContent = record.title;
  document.getElementById("facts").textContent = record.facts;
  document.getElementById("text").textContent = record.text;
  [...list.children].forEach((card, i) => card.classList.toggle("on", i === number));
  showStars(record);

  const songs = document.getElementById("songs");
  songs.innerHTML = "";
  for (const song of record.songs) {
    const item = document.createElement("li");
    const link = document.createElement("a");
    link.textContent = song;
    link.title = "search on YouTube";
    link.target = "_blank";
    link.rel = "noopener";
    link.href = "https://www.youtube.com/results?search_query=" + encodeURIComponent("Bring Me The Horizon " + song);
    item.append(link);
    songs.append(item);
  }
}

records.forEach((record, i) => {
  const card = document.createElement("button");
  const cover = document.createElement("img");
  card.className = "record";
  cover.src = record.cover;
  cover.alt = "";
  card.append(cover, record.title);
  card.onclick = () => {
    show(i);
    document.querySelector(".player").scrollIntoView({ behavior: "smooth", block: "center" });
  };
  list.append(card);
});

vinyl.onclick = () => vinyl.classList.toggle("stopped");
show(0);
