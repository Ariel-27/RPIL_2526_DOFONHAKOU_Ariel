const form = document.getElementById("form-recherche");
const zoneResultats = document.getElementById("resultats");
const btn = form.querySelector(".btn-rechercher");

function couleurScore(score) {
  if (score >= 70) return "var(--good)";
  if (score >= 40) return "var(--mid)";
  return "var(--low)";
}

function carteMentor(mentor) {
  const matieres = mentor.matieres_communes.map(m => `<span class="tag">${m}</span>`).join("");
  const couleur = couleurScore(mentor.score);
  const dispos = mentor.disponibilites.map(d => `${d.jour} ${d.heure}`).join(" · ");

  return `
    <article class="carte-mentor">
      <div class="carte-mentor__nom">${mentor.nom}</div>
      <div class="score">
        <div class="score__valeur" style="color:${couleur}">${mentor.score}</div>
        <div class="score__label">compatibilité</div>
        <div class="score__barre"><div class="score__barre-inner" style="width:${mentor.score}%; background:${couleur}"></div></div>
      </div>
      <div class="carte-mentor__details">
        <div class="carte-mentor__ligne"><strong>Matières en commun :</strong> ${matieres}</div>
        <div class="carte-mentor__ligne"><strong>Disponibilités :</strong> ${dispos}</div>
        <div class="carte-mentor__ligne">
          <span class="tag tag--format">${mentor.format}</span>
          <span class="tag tag--format">Créneau retenu : ${mentor.creneau_compatible}</span>
          ${mentor.filiere ? `<span class="tag tag--format">${mentor.filiere}</span>` : ""}
        </div>
      </div>
    </article>
  `;
}

form.addEventListener("submit", async (e) => {
  e.preventDefault();

  const payload = {
    matieres: document.getElementById("matieres").value,
    jour: document.getElementById("jour").value,
    heure: document.getElementById("heure").value,
    filiere: document.getElementById("filiere").value,
  };

  btn.disabled = true;
  btn.textContent = "Recherche…";
  zoneResultats.innerHTML = "";

  try {
    const reponse = await fetch("/api/rechercher", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await reponse.json();

    if (!reponse.ok) {
      zoneResultats.innerHTML = `<div class="resultats__erreur">${data.erreur || "Une erreur est survenue."}</div>`;
      return;
    }

    if (data.total === 0) {
      zoneResultats.innerHTML = `<div class="resultats__vide">Aucun mentor compatible pour le moment. Essaie un autre créneau ou d'autres matières.</div>`;
      return;
    }

    zoneResultats.innerHTML =
      `<div class="resultats__meta">${data.total} mentor${data.total > 1 ? "s" : ""} trouvé${data.total > 1 ? "s" : ""}</div>` +
      data.resultats.map(carteMentor).join("");

  } catch (err) {
    zoneResultats.innerHTML = `<div class="resultats__erreur">Impossible de contacter le serveur. Vérifie que l'application Flask tourne bien.</div>`;
  } finally {
    btn.disabled = false;
    btn.textContent = "Rechercher";
  }
});