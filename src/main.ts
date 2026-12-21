type CopyState = {
  timer: number;
};

const copyStates = new WeakMap<HTMLButtonElement, CopyState>();
let lastAnnouncement = "";

function announce(button: HTMLButtonElement, message: string, failed = false): void {
  const status = button.parentElement?.querySelector<HTMLElement>(".copy-status");
  if (!status) return;
  const state = copyStates.get(button);
  if (state) window.clearTimeout(state.timer);
  if (message === lastAnnouncement) message += "\u00a0";
  lastAnnouncement = message;
  status.textContent = message;
  status.classList.toggle("copy-failed", failed);
  button.dataset.copyState = failed ? "failed" : "copied";
  const timer = window.setTimeout(() => {
    status.textContent = "";
    button.removeAttribute("data-copy-state");
  }, 2400);
  copyStates.set(button, { timer });
}

async function copyFormula(button: HTMLButtonElement, action: HTMLElement): Promise<void> {
  const formula = action.querySelector<HTMLElement>("code.formula");
  if (!formula) return;
  const text = formula.textContent ?? "";
  try {
    await navigator.clipboard.writeText(text);
    announce(button, "Copied formula");
  } catch {
    announce(button, "Copy failed. Select the formula and copy it manually.", true);
  }
}

function addCopyControls(): void {
  for (const action of document.querySelectorAll<HTMLElement>(
    "article.tutorial .worksheet-action[data-sheet][data-target]",
  )) {
    if (!action.querySelector("code.formula") || action.querySelector("button")) continue;
    const button = document.createElement("button");
    button.type = "button";
    button.className = "copy-formula";
    button.textContent = "Copy formula";
    button.setAttribute(
      "aria-label",
      `Copy formula for ${action.dataset.sheet} ${action.dataset.target}`,
    );
    const status = document.createElement("span");
    status.className = "copy-status";
    status.setAttribute("role", "status");
    action.append(button, status);
    button.addEventListener("click", () => void copyFormula(button, action));
  }
}

function addFigureDialog(): void {
  const figures = [
    ...document.querySelectorAll<HTMLAnchorElement>("article.tutorial figure > a:has(> img)"),
  ];
  if (figures.length === 0 || !("HTMLDialogElement" in window)) return;

  const dialog = document.createElement("dialog");
  dialog.className = "figure-dialog";
  dialog.setAttribute("aria-label", "Enlarged figure");
  const bar = document.createElement("div");
  bar.className = "figure-dialog__bar";
  const caption = document.createElement("p");
  caption.className = "figure-dialog__caption";
  const close = document.createElement("button");
  close.type = "button";
  close.textContent = "Close figure";
  close.addEventListener("click", () => dialog.close());
  bar.append(caption, close);
  const image = document.createElement("img");
  dialog.append(bar, image);
  document.body.append(dialog);

  for (const link of figures) {
    link.setAttribute("aria-haspopup", "dialog");
    link.addEventListener("click", (event) => {
      if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey)
        return;
      event.preventDefault();
      const source = link.querySelector("img");
      if (!source) return;
      image.src = link.href;
      image.alt = source.alt;
      caption.textContent = source.alt ? `Enlarged image: ${source.alt}` : "Enlarged image";
      dialog.showModal();
      close.focus();
    });
  }
  // Clicking the backdrop closes the image while preserving native Escape behavior.
  dialog.addEventListener("click", (event) => {
    if (event.target === dialog) dialog.close();
  });
}

function initializeTutorialInteractions(): void {
  addCopyControls();
  addFigureDialog();
}

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", initializeTutorialInteractions, { once: true });
} else {
  initializeTutorialInteractions();
}
