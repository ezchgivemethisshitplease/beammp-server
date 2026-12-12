import { useBridge } from "@/bridge"

const { events, lua } = useBridge()
const selectors = ".vehicle-grid .grid-content .tile-wrapper, .grid-selector-screen-content .grid-content .tile-wrapper"
const dataEvents = ["VehicleSelectorDataLoaded", "vehicleSelectorDisplayDataSnapshot"]
let showingConfigs = false
let observer = null
let frame = 0
let style = null

function isConfigPath(path) {
  const type = path?.keys?.[0]
  return type === "configsForBrandSubModelOrModel" || type === "configsForModel"
}

function updateBadges() {
  frame = 0
  const wrappers = [...document.querySelectorAll(selectors)]
  const tiles = wrappers.filter(wrapper => wrapper.querySelector(".tile > .item-label > .item-name"))
  for (const badge of document.querySelectorAll(".config-order-badge")) {
    if (!showingConfigs || !tiles.some(tile => tile.contains(badge))) badge.remove()
  }
  if (!showingConfigs) return
  const total = tiles.length
  tiles.forEach((wrapper, index) => {
    const label = wrapper.querySelector(".tile > .item-label")
    let badge = label.querySelector(":scope > .config-order-badge")
    if (!badge) {
      badge = document.createElement("span")
      badge.className = "config-order-badge"
      label.insertBefore(badge, label.firstChild)
    }
    const number = `${index + 1} / ${total}`
    if (badge.textContent !== number) badge.textContent = number
    badge.setAttribute("aria-label", `Configuration ${index + 1} of ${total}`)
  })
}

function scheduleUpdate() {
  if (!frame) frame = requestAnimationFrame(updateBadges)
}

function onSnapshot(payload) {
  if (payload?.backendName !== "vehicleSelector" || !payload.snapshot?.path) return
  showingConfigs = isConfigPath(payload.snapshot.path)
  scheduleUpdate()
}

export async function onLoad() {
  style = document.createElement("style")
  style.textContent = `.config-order-badge{display:inline-block;flex:none;margin-right:.35em;padding:.1em .35em;border-radius:.25em;background:#f4a641;color:#1b1b1b;font-size:.78em;font-weight:700;white-space:nowrap}`
  document.head.appendChild(style)
  for (const name of dataEvents) events.on(name, onSnapshot)
  observer = new MutationObserver(scheduleUpdate)
  observer.observe(document.body, { childList: true, subtree: true })
  try {
    showingConfigs = isConfigPath(await lua.ui_vehicleSelector_general.resolveCurrentSelectorPath())
  } catch (error) {
    console.warn("Config order badges: selector path unavailable", error)
  }
  scheduleUpdate()
}

export function onUnload() {
  for (const name of dataEvents) events.off(name, onSnapshot)
  observer?.disconnect()
  observer = null
  if (frame) cancelAnimationFrame(frame)
  frame = 0
  showingConfigs = false
  for (const badge of document.querySelectorAll(".config-order-badge")) badge.remove()
  style?.remove()
  style = null
}
