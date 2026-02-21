from flask import Flask, render_template, request
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

app = Flask(__name__)

# Create tree folder
if not os.path.exists("static/trees"):
    os.makedirs("static/trees")


# ===============================
# Node Class
# ===============================

class Node:
    def __init__(self, symbol=None, weight=0):
        self.symbol = symbol
        self.weight = weight
        self.parent = None
        self.left = None
        self.right = None


# ===============================
# Dynamic Huffman (Educational FGK)
# ===============================

class AdaptiveHuffman:

    def __init__(self):
        self.NYT = Node("NYT", 0)
        self.root = self.NYT
        self.nodes = {"NYT": self.NYT}

    # ---------------------------
    # Get binary code of node
    # ---------------------------
    def get_code(self, node):
        code = ""
        while node.parent:
            if node.parent.left == node:
                code = "0" + code
            else:
                code = "1" + code
            node = node.parent
        return code

    # ---------------------------
    # Update weights upward
    # ---------------------------
    def update_weights(self, node):
        while node:
            node.weight += 1
            node = node.parent

    # ---------------------------
    # Encode
    # ---------------------------
    def encode(self, text):
        encoded = ""
        steps = []

        for idx, ch in enumerate(text):

            if ch in self.nodes:
                node = self.nodes[ch]
                encoded += self.get_code(node)
            else:
                # NYT code + ASCII
                encoded += self.get_code(self.NYT)
                encoded += format(ord(ch), '08b')

                new_internal = Node(None, 0)
                new_symbol = Node(ch, 0)

                new_internal.left = self.NYT
                new_internal.right = new_symbol

                new_internal.parent = self.NYT.parent

                if self.NYT.parent:
                    if self.NYT.parent.left == self.NYT:
                        self.NYT.parent.left = new_internal
                    else:
                        self.NYT.parent.right = new_internal
                else:
                    self.root = new_internal

                self.NYT.parent = new_internal
                new_symbol.parent = new_internal

                self.nodes[ch] = new_symbol
                node = new_symbol

            self.update_weights(node)

            # Save tree diagram
            filename = f"static/trees/tree_{idx}.png"
            self.plot_tree(self.root, filename)
            steps.append(filename)

        return encoded, steps

    # ---------------------------
    # Decode
    # ---------------------------
    def decode(self, encoded):
        decoded = ""
        current = self.root
        i = 0

        while i < len(encoded):

            while current.symbol is None:
                if encoded[i] == '0':
                    current = current.left
                else:
                    current = current.right
                i += 1

            if current.symbol == "NYT":
                byte = encoded[i:i+8]
                ch = chr(int(byte, 2))
                i += 8
                decoded += ch

                # Insert new symbol
                new_internal = Node(None, 0)
                new_symbol = Node(ch, 0)

                new_internal.left = self.NYT
                new_internal.right = new_symbol
                new_internal.parent = self.NYT.parent

                if self.NYT.parent:
                    if self.NYT.parent.left == self.NYT:
                        self.NYT.parent.left = new_internal
                    else:
                        self.NYT.parent.right = new_internal
                else:
                    self.root = new_internal

                self.NYT.parent = new_internal
                new_symbol.parent = new_internal

                self.nodes[ch] = new_symbol
                node = new_symbol

            else:
                decoded += current.symbol
                node = self.nodes[current.symbol]

            self.update_weights(node)
            current = self.root

        return decoded

    # ---------------------------
    # Plot Tree
    # ---------------------------
    def plot_tree(self, node, filename):
        fig, ax = plt.subplots(figsize=(8, 5))
        positions = {}
        edges = []

        def traverse(n, x=0, y=0, dx=1):
            if not n:
                return
            positions[n] = (x, y)

            if n.left:
                edges.append((n, n.left, "0"))
                traverse(n.left, x - dx, y - 1, dx/2)
            if n.right:
                edges.append((n, n.right, "1"))
                traverse(n.right, x + dx, y - 1, dx/2)

        traverse(node)

        for n, (x, y) in positions.items():
            label = f"{n.symbol}:{n.weight}" if n.symbol else f"{n.weight}"
            ax.text(x, y, label, ha='center', va='center',
                    bbox=dict(facecolor='lightblue'))

        for parent, child, bit in edges:
            x1, y1 = positions[parent]
            x2, y2 = positions[child]
            ax.plot([x1, x2], [y1, y2], 'k-')
            ax.text((x1+x2)/2, (y1+y2)/2, bit, color='red')

        ax.axis('off')
        plt.tight_layout()
        plt.savefig(filename)
        plt.close()


# ===============================
# Routes
# ===============================

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    text = request.form["text"]

    # Clear old tree images
    for f in os.listdir("static/trees"):
        os.remove(os.path.join("static/trees", f))

    encoder = AdaptiveHuffman()
    encoded, steps = encoder.encode(text)

    decoder = AdaptiveHuffman()
    decoded = decoder.decode(encoded)

    return render_template(
        "index.html",
        original=text,
        encoded=encoded,
        decoded=decoded,
        steps=steps
    )


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)