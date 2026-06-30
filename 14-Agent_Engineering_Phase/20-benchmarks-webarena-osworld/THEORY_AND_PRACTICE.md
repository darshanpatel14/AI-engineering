# Topic 20: Benchmarks (WebArena & OSWorld)

## 1. High-Level Theory: GUI vs API
SWE-bench (Topic 19) tests if an Agent can use a Terminal and read Code.
But what if the Agent needs to book a flight on Expedia, or configure network settings in the Windows Control Panel?

Most software doesn't have a clean API. Agents must learn to interact with Graphical User Interfaces (GUIs).

### WebArena
WebArena evaluates an Agent's ability to browse the web.
The Agent is given a headless browser (via Playwright or Puppeteer) and a goal: *"Log into Magento and apply a 10% discount to all shoes."*
The Agent must parse the DOM, find the buttons, inject javascript `click()` events, and navigate multiple pages to succeed.

### OSWorld
OSWorld goes even further. It evaluates an Agent's ability to use a full Operating System (Ubuntu, Windows).
The Agent receives screenshots of the desktop. It must output exact X,Y coordinates for mouse clicks, and exact keyboard keystrokes to open apps, drag windows, and change system settings.

### Why this matters
The holy grail of Agent Engineering is "Computer Use" (which Claude 3.5 Sonnet recently released natively). Benchmarks like WebArena and OSWorld are the only way to mathematically prove that your multi-modal Vision Agent actually clicked the right button.

## 2. Industry Standard Frameworks
- **WebArena:** Used to evaluate DOM-based web navigation agents.
- **OSWorld:** Used to evaluate pixel-based Desktop manipulation agents.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The DOM Hallucination**
> Modern websites use dynamically generated CSS classes (e.g., Tailwind or React). If an Agent is trained to look for `<button id="submit">`, it will completely fail on `<button class="css-1a2b3c">`.
> **Production Fix:** Web Agents must rely on Accessibility Labels (ARIA tags) or Vision-Based OCR (bounding boxes on a screenshot), rather than trying to parse raw HTML DOM structures, which change constantly.

## 4. Practice Lab
The `production_webarena.py` file simulates a WebArena evaluation, demonstrating how an Agent uses DOM parsing and simulated mouse clicks to achieve a goal, rather than just returning a text answer.
