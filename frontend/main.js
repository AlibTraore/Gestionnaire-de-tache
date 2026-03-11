const nomTache = document.getElementById('nom');
const description = document.getElementById('desc');
const button = document.getElementById('add-btn');



button.addEventListener("click", async function () {
    await enoyerTache();
});

async function enoyerTache() {
    const tacheValue = nomTache.value;
    const descValue = description.value;
    if (tacheValue.trim() === "" || descValue.trim() === "") {
        alert("Le champ est vide !"); // Empêche l'envoi
        return;
    }
    try {
        const response = await fetch('/ajouter', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                champName: tacheValue,
                champDesc: descValue
            })
        });

        const data = await response.json();
        console.log("Tâche ajoutée :", data);

        // Recharger la page automatiquement pour mettre à jour le tableau
        window.location.reload();

    } catch (error) {
        console.error("Erreur lors de l'envoi :", error);
    }
}

async function afficherData() {
    try {
        const response = await fetch('/afficher');
        const data2 = await response.json();

        // 2. On sélectionne le tableau dans le HTML
        const table = document.querySelector(".table table");

        // 3. On boucle sur chaque élément (tâche) de la liste renvoyée par Python
        for (let tache of data2) {
            const ligne = table.insertRow(); // Crée une balise <tr>

            // Crée 3 balises <td> dans la ligne
            const cellId = ligne.insertCell(0);
            const cellNom = ligne.insertCell(1);
            const cellDesc = ligne.insertCell(2);

            // On remplit les cellules avec les clés venant de ta base de données
            // (Assure-toi que "id" est bien le nom de ta colonne id)
            cellId.textContent = tache.id || "-";
            cellNom.textContent = tache.nom_tache;
            cellDesc.textContent = tache.description;
        }

        // Si on a récupéré au moins une tâche, on cache le message vide
        if (data2.length > 0) {
            document.querySelector(".empty-msg").style.display = 'none';
        }


    } catch (error) {
        console.error("Erreur :", error);
    }
}

// 4. On exécute la fonction dès que la page est chargée
window.addEventListener("DOMContentLoaded", afficherData);