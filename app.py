from flask import Flask, render_template, request

app = Flask(__name__)
ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def generate_key_phrase_alphabet(phrase):
    unique = []
    for ch in phrase.upper():
        if ch in ABC and ch not in unique:
            unique.append(ch)
    return "".join(unique) + "".join(ch for ch in ABC if ch not in unique)


def caesar_key_phrase(text, key, decrypt=False):
    if not key.strip():
        raise ValueError("Please enter a key phrase.")
    cipher = generate_key_phrase_alphabet(key)
    mapping = ({cipher[i]: ABC[i] for i in range(26)} if decrypt
               else {ABC[i]: cipher[i] for i in range(26)})
    return "".join(
        (mapping[ch.upper()] if ch.upper() in ABC else ch).lower()
        if ch.islower() else
        (mapping[ch] if ch in ABC else ch)
        for ch in text
    )


def prepare_playfair_key(keyword):
    if not keyword.strip():
        raise ValueError("Please enter a Playfair keyword.")
    letters, seen = [], set()
    for ch in keyword.upper().replace("J", "I"):
        if ch in ABC and ch not in seen:
            seen.add(ch)
            letters.append(ch)
    for ch in "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if ch not in seen:
            letters.append(ch)
    matrix = [letters[i:i + 5] for i in range(0, 25, 5)]
    positions = {matrix[r][c]: (r, c) for r in range(5) for c in range(5)}
    return matrix, positions


def playfair_cipher(text, keyword, decrypt=False):
    matrix, pos = prepare_playfair_key(keyword)
    clean = "".join(ch.upper().replace("J", "I") for ch in text if ch.upper() in ABC)
    if not clean:
        raise ValueError("Enter a message containing English letters.")
    pairs = []
    if decrypt:
        if len(clean) % 2:
            raise ValueError("Playfair ciphertext must contain an even number of letters.")
        pairs = [(clean[i], clean[i + 1]) for i in range(0, len(clean), 2)]
    else:
        i = 0
        while i < len(clean):
            a = clean[i]
            if i + 1 >= len(clean):
                pairs.append((a, "X"))
                i += 1
            elif clean[i + 1] == a:
                pairs.append((a, "X"))
                i += 1
            else:
                pairs.append((a, clean[i + 1]))
                i += 2

    shift = -1 if decrypt else 1
    output = []
    for a, b in pairs:
        r1, c1 = pos[a]
        r2, c2 = pos[b]
        if r1 == r2:
            output.extend([matrix[r1][(c1 + shift) % 5], matrix[r2][(c2 + shift) % 5]])
        elif c1 == c2:
            output.extend([matrix[(r1 + shift) % 5][c1], matrix[(r2 + shift) % 5][c2]])
        else:
            output.extend([matrix[r1][c2], matrix[r2][c1]])
    return "".join(output)


def vigenere_cipher(text, keyword, decrypt=False):
    if not keyword.strip() or not keyword.isascii() or not keyword.isalpha():
        raise ValueError("Vigenere keyword must contain English letters A-Z only.")
    key, index, output = keyword.upper(), 0, []
    for ch in text:
        if ch.upper() in ABC:
            shift = ord(key[index % len(key)]) - 65
            if decrypt:
                shift = -shift
            base = 65 if ch.isupper() else 97
            output.append(chr((ord(ch) - base + shift) % 26 + base))
            index += 1
        else:
            output.append(ch)
    return "".join(output)


def rail_fence_cipher(text, num_rails, decrypt=False):
    try:
        rails = int(num_rails)
    except (TypeError, ValueError):
        raise ValueError("Number of rails must be an integer of at least 2.")
    if rails < 2:
        raise ValueError("Number of rails must be at least 2.")
    if not text:
        raise ValueError("Please enter a message.")
    pattern, rail, direction = [], 0, 1
    for col in range(len(text)):
        pattern.append((rail, col))
        rail += direction
        if rail == 0 or rail == rails - 1:
            direction *= -1
    if not decrypt:
        fence = [[] for _ in range(rails)]
        for i, (row, _) in enumerate(pattern):
            fence[row].append(text[i])
        return "".join("".join(row) for row in fence)
    ordered = sorted(pattern, key=lambda p: (p[0], p[1]))
    chars = {p: ch for p, ch in zip(ordered, text)}
    return "".join(chars[p] for p in pattern)


def simple_columnar_cipher(text, keyword, decrypt=False):
    if not keyword.strip() or not keyword.isascii() or not keyword.isalpha():
        raise ValueError("Columnar keyword must contain English letters A-Z only.")
    if not text:
        raise ValueError("Please enter a message.")
    key = keyword.upper()
    width = len(key)
    order = [i for i, _ in sorted(enumerate(key), key=lambda x: (x[1], x[0]))]
    if not decrypt:
        padded = text + "X" * ((-len(text)) % width)
        rows = [padded[i:i + width] for i in range(0, len(padded), width)]
        return "".join(rows[r][c] for c in order for r in range(len(rows)))
    if len(text) % width:
        raise ValueError("Ciphertext length must be divisible by the keyword length.")
    height, grid, index = len(text) // width, [[""] * width for _ in range(len(text) // width)], 0
    for col in order:
        for row in range(height):
            grid[row][col] = text[index]
            index += 1
    return "".join("".join(row) for row in grid)


DESCRIPTIONS = {
    "1. Caesar Key Phrase": "MONOALPHABETIC SUBSTITUTION\\nBuild a 26-letter cipher alphabet from unique letters in the key phrase, followed by unused A-Z letters.",
    "2. Playfair Cipher": "POLYGRAPHIC SUBSTITUTION\\nBuild a 5 x 5 matrix, combining I and J. Encrypt letter pairs using row, column, and rectangle rules. X is used for repeated letters and odd-length padding.",
    "3. Vigenere Cipher": "POLYALPHABETIC SUBSTITUTION\\nRepeat the keyword and shift each English letter by its matching key letter. Spaces and punctuation do not consume key letters.",
    "4. Rail Fence Cipher": "TRANSPOSITION\\nWrite the message in a zigzag across at least two rails, then read row by row.",
    "5. Simple Columnar": "TRANSPOSITION\\nWrite the message in rows with keyword-length width, pad with X, then read columns in alphabetical keyword order. Ties go left to right."
}


@app.route("/", methods=["GET", "POST"])
def index():
    selected = "1. Caesar Key Phrase"
    mode, key, text, result, error = "Encrypt", "", "", None, None
    if request.method == "POST":
        selected = request.form.get("cipher", selected)
        mode = request.form.get("mode", "Encrypt")
        key = request.form.get("key", "").strip()
        text = request.form.get("text", "")
        try:
            if selected not in DESCRIPTIONS:
                raise ValueError("Please select a valid cipher.")
            if not text.strip():
                raise ValueError("Please enter a message.")
            decrypt = mode == "Decrypt"
            if selected == "1. Caesar Key Phrase":
                result = caesar_key_phrase(text, key, decrypt)
            elif selected == "2. Playfair Cipher":
                result = playfair_cipher(text, key, decrypt)
            elif selected == "3. Vigenere Cipher":
                result = vigenere_cipher(text, key, decrypt)
            elif selected == "4. Rail Fence Cipher":
                result = rail_fence_cipher(text, key, decrypt)
            elif selected == "5. Simple Columnar":
                result = simple_columnar_cipher(text, key, decrypt)
        except ValueError as exc:
            error = str(exc)
    return render_template("index.html", descriptions=DESCRIPTIONS, selected_cipher=selected,
                           mode=mode, key=key, text=text, result=result, error=error)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
