const moveDetails = {
  k: { name: "Kivi", symbol: "🪨" },
  p: { name: "Paperi", symbol: "📄" },
  s: { name: "Sakset", symbol: "✂️" },
};

const modeDetails = {
  a: { first: "PELAAJA 1", second: "PELAAJA 2", you: "PELAAJA 1", opponent: "PELAAJA 2" },
  b: { first: "PELAAJA", second: "HELPPO TEKOÄLY", you: "SINÄ", opponent: "HELPPO TEKOÄLY" },
  c: { first: "PELAAJA", second: "VAIKEA TEKOÄLY", you: "SINÄ", opponent: "VAIKEA TEKOÄLY" },
};

let selectedMode = "b";
let gameState = { active: false };
let selectedMoves = { first: null, second: null };

const modeButtons = [...document.querySelectorAll(".mode-button")];
const choiceButtons = [...document.querySelectorAll(".choice-button")];
const startButton = document.querySelector("#start-game");
const playButton = document.querySelector("#play-round");

function showError(message = "") {
  document.querySelector("#play-error").textContent = message;
}

async function postJson(url, payload) {
  const response = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  const data = await response.json();
  if (!response.ok) throw new Error(data.error || "Pyyntö ei onnistunut.");
  return data;
}

function updateModeControls() {
  modeButtons.forEach((button) => {
    const selected = button.dataset.mode === selectedMode;
    button.classList.toggle("is-selected", selected);
    button.setAttribute("aria-pressed", String(selected));
  });
  const labels = modeDetails[selectedMode];
  document.querySelector("#first-player-label").textContent = labels.first;
  document.querySelector("#second-player-label").textContent = labels.second;
  document.querySelector("#you-name").textContent = labels.you;
  document.querySelector("#opponent-name").textContent = labels.opponent;
  document.querySelector("#first-picker-label").textContent = selectedMode === "a" ? "PELAAJA 1" : "SINUN SIIRTOSI";
  document.querySelector("[data-picker='second']").hidden = selectedMode !== "a";
  document.querySelector("#first-pick-hint").textContent = selectedMoves.first ? "VALITTU" : "VALITSE YKSI";
}

function renderHistory(history) {
  const list = document.querySelector("#history-list");
  list.replaceChildren();
  document.querySelector("#history-total").textContent = history.length ? `${gameState.round_count} KIERROSTA` : "EI KIERROKSIA";
  if (!history.length) {
    const empty = document.createElement("p");
    empty.className = "history-empty";
    empty.textContent = "Ensimmäinen kierros odottaa.";
    list.append(empty);
    return;
  }

  for (const round of history) {
    const row = document.createElement("div");
    row.className = "history-row";
    const number = document.createElement("span");
    number.className = "history-round";
    number.textContent = `#${String(round.number).padStart(2, "0")}`;
    row.append(number);

    for (const move of [round.first_move, round.second_move]) {
      const choice = document.createElement("span");
      choice.className = "history-choice";
      const icon = document.createElement("span");
      icon.className = "history-choice-icon";
      icon.setAttribute("aria-hidden", "true");
      icon.textContent = moveDetails[move].symbol;
      const name = document.createElement("span");
      name.textContent = moveDetails[move].name;
      choice.append(icon, name);
      row.append(choice);
    }

    const result = document.createElement("span");
    result.className = "history-result";
    const firstWon = round.result.startsWith("Pelaaja 1 voitti") || round.result.startsWith("Sinä voitit");
    if (firstWon) result.classList.add("is-win");
    if (round.result.includes("voitti") && !firstWon) result.classList.add("is-loss");
    result.textContent = round.result;
    row.append(result);
    list.append(row);
  }
}

function render() {
  const scores = gameState.scores || { first: 0, second: 0, ties: 0 };
  document.querySelector("#first-score").textContent = scores.first;
  document.querySelector("#second-score").textContent = scores.second;
  document.querySelector("#draw-score").textContent = scores.ties;
  document.querySelector("#round-count").textContent = String(gameState.round_count || 0).padStart(2, "0");

  const last = gameState.last_round;
  const ottelunVoittaja = {
    first: gameState.mode === "a" ? "Pelaaja 1 voitti ottelun." : "Sinä voitit ottelun.",
    second: gameState.mode === "a" ? "Pelaaja 2 voitti ottelun." : "Tietokone voitti ottelun.",
    draw: "Ottelu päättyi tasapeliin.",
  }[gameState.winner];
  document.querySelector("#status-mark").textContent = gameState.finished ? "✓" : last ? (last.result === "Tasapeli" ? "=" : "!") : "—";
  document.querySelector("#status-message").textContent = last
    ? (gameState.finished ? ottelunVoittaja : last.result)
    : gameState.active ? "Valitse siirtosi." : "Valitse pelimuoto ja aloita.";
  document.querySelector("#first-last-move").textContent = last ? moveDetails[last.first_move].symbol : "?";
  document.querySelector("#second-last-move").textContent = last ? moveDetails[last.second_move].symbol : "?";
  document.querySelector("#first-last-label").textContent = last ? moveDetails[last.first_move].name : "Odottaa siirtoa";
  document.querySelector("#second-last-label").textContent = last ? moveDetails[last.second_move].name : "Odottaa siirtoa";
  renderHistory(gameState.history || []);
  choiceButtons.forEach((button) => { button.disabled = !gameState.active; });
  playButton.disabled = !gameState.active || !selectedMoves.first || (selectedMode === "a" && !selectedMoves.second);
}

function resetSelections() {
  selectedMoves = { first: null, second: null };
  choiceButtons.forEach((button) => button.setAttribute("aria-pressed", "false"));
  updateModeControls();
}

async function startGame() {
  showError();
  try {
    gameState = await postJson("/api/new-game", { mode: selectedMode });
    resetSelections();
    document.querySelector("#start-game").innerHTML = 'Uusi peli <span aria-hidden="true">↗</span>';
    render();
  } catch (error) {
    showError(error.message);
  }
}

modeButtons.forEach((button) => {
  button.addEventListener("click", () => {
    selectedMode = button.dataset.mode;
    updateModeControls();
    startGame();
  });
});

startButton.addEventListener("click", startGame);

choiceButtons.forEach((button) => {
  button.addEventListener("click", () => {
    const player = button.dataset.player;
    selectedMoves[player] = button.dataset.move;
    document.querySelectorAll(`.choice-button[data-player="${player}"]`).forEach((choice) => {
      choice.setAttribute("aria-pressed", String(choice === button));
    });
    if (player === "first") {
      document.querySelector("#first-pick-hint").textContent = "VALITTU";
    }
    showError();
    render();
  });
});

playButton.addEventListener("click", async () => {
  showError();
  try {
    gameState = await postJson("/api/move", {
      move: selectedMoves.first,
      ...(selectedMode === "a" ? { opponent_move: selectedMoves.second } : {}),
    });
    resetSelections();
    render();
  } catch (error) {
    showError(error.message);
  }
});

updateModeControls();
fetch("/api/state")
  .then((response) => response.json())
  .then((state) => {
    gameState = state;
    if (state.mode) {
      selectedMode = state.mode;
      updateModeControls();
      document.querySelector("#start-game").innerHTML = 'Uusi peli <span aria-hidden="true">↗</span>';
    }
    render();
  })
  .catch(() => render());