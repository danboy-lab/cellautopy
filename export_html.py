from typing import List

def export_html(frames: List[str], delay: float, filename: str = "automata.html"):
    # Convert frames to JS-friendly arrays
    js_frames = [
        frame.split("\n")
        for frame in frames
    ]

    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Cellular Automata</title>

<style>
body {{
    margin: 0;
    padding: 0;
    background: white;
    display: flex;
    justify-content: center;
    align-items: center;
    height: 100vh;
}}

#container {{
    display: grid;
    gap: 1px;
    background: #ccc;
}}

.cell {{
    width: 16px;
    height: 16px;
    background: white;
}}

</style>
</head>
<body>

<div id="container"></div>

<script>
const frames = {js_frames};
let frameIndex = 0;
const delay = {int(delay * 1000)};

const colors = {{
    " ": "#ffffff", // Empty
    "#": "#333333", // Wall
    "T": "#2e7d32", // Tree
    "~": "#1976d2", // Water
    ".": "#81c784", // Grass
    "^": "#8d6e63"  // Mountain
}};

const container = document.getElementById("container");

function renderFrame(frame) {{
    const rows = frame.length;
    const cols = frame[0].length;

    container.style.gridTemplateColumns = `repeat(${{cols}}, 16px)`;
    container.innerHTML = "";

    for (let r = 0; r < rows; r++) {{
        for (let c = 0; c < cols; c++) {{
            const cell = document.createElement("div");
            cell.className = "cell";
            const symbol = frame[r][c];
            cell.style.backgroundColor = colors[symbol] || "#ff00ff";
            container.appendChild(cell);
        }}
    }}
}}

function tick() {{
    renderFrame(frames[frameIndex]);
    frameIndex = (frameIndex + 1) % frames.length;
}}

tick();
setInterval(tick, delay);
</script>

</body>
</html>
"""

    with open(filename, "w", encoding="utf-8") as f:
        f.write(html)
