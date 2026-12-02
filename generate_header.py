
import base64
import urllib.request
from html import escape
from pathlib import Path

# ==================================================
# CONFIGURATION
# ==================================================

WIDTH = 650
HEIGHT = 466

LOGO_URL = (
    "https://res.cloudinary.com/z9mdashc/image/upload/"
    "e_trim/v1796239972/New_Project_b8pnqi.png"
)

HERO_URL = (
    "https://res.cloudinary.com/z9mdashc/image/upload/"
    "e_trim/v1789121603/New_Project_5_hindcw.png"
)

PHRASES = [
    "Cybersecurity Undergraduate",
    "Aspiring Ethical Hacker",
    "Network Security Enthusiast",
    "Linux & Open Source Enthusiast",
    "Beyond the Firewall. Within the Code."
]

TAPE_ANGLE = -12
TAPE_HEIGHT = 34

TAPE_1_Y = 235
TAPE_2_Y = 283

TAPE_1_SPEED = 18
TAPE_2_SPEED = 22

# ==================================================
# DOWNLOAD AND EMBED ORIGINAL IMAGES
# ==================================================

def embed_image(url):
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    with urllib.request.urlopen(
        request,
        timeout=30
    ) as response:
        mime = response.headers.get_content_type()
        data = response.read()

    if not mime.startswith("image/"):
        raise ValueError(
            f"Invalid image response: {url}"
        )

    encoded = base64.b64encode(data).decode("ascii")

    return f"data:{mime};base64,{encoded}"


print("Downloading original logo...")
logo = embed_image(LOGO_URL)

print("Downloading original hero photograph...")
hero = embed_image(HERO_URL)

# ==================================================
# TYPING ANIMATION
# ==================================================

frames = []
clock = 0.0

for phrase in PHRASES:

    # Typing
    for i in range(len(phrase) + 1):
        frames.append(
            (clock, clock + 0.065, phrase[:i])
        )
        clock += 0.065

    # Hold completed text
    frames.append(
        (clock, clock + 1.5, phrase)
    )
    clock += 1.5

    # Delete text
    for i in range(len(phrase) - 1, -1, -1):
        frames.append(
            (clock, clock + 0.035, phrase[:i])
        )
        clock += 0.035

    clock += 0.3

total_duration = clock

typing_elements = []

for start, end, content in frames:

    if not content:
        continue

    timeline = {
        0.0: 0,
        start: 1,
        end: 0,
        total_duration: 0
    }

    points = sorted(timeline)

    key_times = ";".join(
        f"{point / total_duration:.8f}"
        for point in points
    )

    values = ";".join(
        str(timeline[point])
        for point in points
    )

    typing_elements.append(f"""
        <text
            x="325"
            y="111"
            text-anchor="middle"
            dominant-baseline="central"
            font-family="monospace"
            font-size="21"
            font-weight="600"
            fill="#00B8D9"
            opacity="0">

            {escape(content)}

            <animate
                attributeName="opacity"
                values="{values}"
                keyTimes="{key_times}"
                calcMode="discrete"
                dur="{total_duration}s"
                repeatCount="indefinite"/>

        </text>
    """)

typing_svg = "\n".join(typing_elements)

# ==================================================
# ANIMATED CAUTION TAPE TEXT
# ==================================================

def create_tape_text(
    y,
    message,
    speed,
    reverse=False
):

    period = 760

    elements = []

    for index in range(-2, 4):

        x = index * period

        elements.append(f"""
            <text
                x="{x}"
                y="{y}"
                textLength="730"
                lengthAdjust="spacing"
                font-family="Arial, Helvetica, sans-serif"
                font-weight="800"
                font-size="11"
                letter-spacing="2.4"
                dominant-baseline="central"
                fill="#FFFFFF">

                {escape(message)}

            </text>
        """)

    if reverse:
        animation_from = f"-{period} 0"
        animation_to = "0 0"
    else:
        animation_from = "0 0"
        animation_to = f"-{period} 0"

    return f"""
        <g>

            <animateTransform
                attributeName="transform"
                type="translate"
                from="{animation_from}"
                to="{animation_to}"
                dur="{speed}s"
                repeatCount="indefinite"/>

            {"".join(elements)}

        </g>
    """


tape_1_text = create_tape_text(
    TAPE_1_Y + TAPE_HEIGHT / 2,
    "ETHICAL HACKING   ◆   SECURITY RESEARCH   ◆   NETWORKING   ◆   CYBERSECURITY   ◆",
    TAPE_1_SPEED
)

tape_2_text = create_tape_text(
    TAPE_2_Y + TAPE_HEIGHT / 2,
    "NETWORK SECURITY   ◆   PENETRATION TESTING   ◆   ETHICAL HACKING   ◆   BLUE TEAM   ◆",
    TAPE_2_SPEED,
    reverse=True
)

# ==================================================
# COMPLETE ANIMATED SVG
# ==================================================

svg = f"""<svg
    xmlns="http://www.w3.org/2000/svg"
    xmlns:xlink="http://www.w3.org/1999/xlink"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}">

    <defs>

        <!-- Diagonal caution pattern -->

        <pattern
            id="cautionPattern"
            width="12"
            height="12"
            patternUnits="userSpaceOnUse"
            patternTransform="rotate(35)">

            <rect
                width="12"
                height="12"
                fill="#080808"/>

            <path
                d="M0 0V12"
                stroke="#303030"
                stroke-width="2"/>

        </pattern>

        <!-- Alternate stripe direction -->

        <pattern
            id="cautionPatternReverse"
            width="12"
            height="12"
            patternUnits="userSpaceOnUse"
            patternTransform="rotate(-35)">

            <rect
                width="12"
                height="12"
                fill="#080808"/>

            <path
                d="M0 0V12"
                stroke="#303030"
                stroke-width="2"/>

        </pattern>

        <!-- Soft tape shadows -->

        <filter
            id="tapeShadow"
            x="-20%"
            y="-150%"
            width="140%"
            height="400%">

            <feDropShadow
                dx="0"
                dy="7"
                stdDeviation="6"
                flood-color="#000000"
                flood-opacity="0.30"/>

        </filter>

        <!-- Keep background inside canvas -->

        <clipPath id="canvasClip">

            <rect
                width="{WIDTH}"
                height="{HEIGHT}"/>

        </clipPath>

        <!-- Tape clipping areas -->

        <clipPath id="tape1Clip">

            <rect
                x="-250"
                y="{TAPE_1_Y}"
                width="1150"
                height="{TAPE_HEIGHT}"/>

        </clipPath>

        <clipPath id="tape2Clip">

            <rect
                x="-250"
                y="{TAPE_2_Y}"
                width="1150"
                height="{TAPE_HEIGHT}"/>

        </clipPath>

    </defs>

    <!-- =========================================
         BACKGROUND
    ========================================== -->

    <rect
        width="{WIDTH}"
        height="{HEIGHT}"
        fill="#FFFFFF"/>

    <!-- =========================================
         DIAGONAL ANIMATED CAUTION TAPES
    ========================================== -->

    <g clip-path="url(#canvasClip)">

        <g transform="rotate({TAPE_ANGLE} 325 250)">

            <!-- First black ribbon -->

            <rect
                x="-250"
                y="{TAPE_1_Y}"
                width="1150"
                height="{TAPE_HEIGHT}"
                fill="url(#cautionPattern)"
                stroke="#222222"
                stroke-width="0.7"
                filter="url(#tapeShadow)"/>

            <!-- First scrolling text -->

            <g clip-path="url(#tape1Clip)">

                {tape_1_text}

            </g>

            <!-- Second black ribbon -->

            <rect
                x="-250"
                y="{TAPE_2_Y}"
                width="1150"
                height="{TAPE_HEIGHT}"
                fill="url(#cautionPatternReverse)"
                stroke="#222222"
                stroke-width="0.7"
                filter="url(#tapeShadow)"/>

            <!-- Second scrolling text -->

            <g clip-path="url(#tape2Clip)">

                {tape_2_text}

            </g>

        </g>

    </g>

    <!-- =========================================
         ORIGINAL PERSONAL BRAND LOGO
    ========================================== -->

    <image
        x="185"
        y="4"
        width="280"
        height="56"
        preserveAspectRatio="xMidYMid meet"
        xlink:href="{logo}"/>

    <!-- =========================================
         ANIMATED INTRODUCTION
    ========================================== -->

    {typing_svg}

    <!-- =========================================
         ORIGINAL HERO PHOTOGRAPH
    ========================================== -->

    <image
        x="16.25"
        y="146"
        width="617.5"
        height="310"
        preserveAspectRatio="xMidYMid meet"
        xlink:href="{hero}"/>

</svg>
"""

# ==================================================
# EXPORT
# ==================================================

output = Path("animated-header.svg")

output.write_text(
    svg,
    encoding="utf-8"
)

print()
print("=" * 50)
print("Animated header successfully generated!")
print("=" * 50)
print(f"File: {output.resolve()}")
print(f"Size: {output.stat().st_size / 1024:.2f} KB")
print()
print("Open animated-header.svg in your browser.")
print("Upload it to your GitHub profile repository.")
