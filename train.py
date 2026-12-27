
import re
import torch
import torch.nn as nn
import torch.nn.functional as F

# Settings
BLOCK_SIZE = 32
BATCH_SIZE = 16
EPOCHS = 200
EMBED_SIZE = 64
HEADS = 4
LAYERS = 2
DEVICE = "cpu"

torch.manual_seed(42)

# Read training information
with open("knowledge.txt", "r", encoding="utf-8") as file:
    text = file.read().lower()

# Split text into words and punctuation
def tokenize(text):
    return re.findall(r"[a-z0-9']+|[^\w\s]", text.lower())

words = tokenize(text)

# Build vocabulary
vocabulary = ["<unk>", "<bos>"] + sorted(set(words))
word_to_id = {word: i for i, word in enumerate(vocabulary)}

data = torch.tensor(
    [word_to_id[word] for word in words],
    dtype=torch.long
)

data = torch.cat([
    torch.tensor([word_to_id["<bos>"]]),
    data
])

vocab_size = len(vocabulary)

print("Vocabulary size:", vocab_size)
print("Training tokens:", len(data))

if len(data) <= BLOCK_SIZE:
    raise ValueError("Please add more text to knowledge.txt!")

# Create training examples
inputs = torch.stack([
    data[i:i + BLOCK_SIZE]
    for i in range(len(data) - BLOCK_SIZE)
])

targets = torch.stack([
    data[i + 1:i + BLOCK_SIZE + 1]
    for i in range(len(data) - BLOCK_SIZE)
])

# Transformer model
class MyAI(nn.Module):
    def __init__(self):
        super().__init__()

        self.embedding = nn.Embedding(vocab_size, EMBED_SIZE)
        self.position = nn.Embedding(BLOCK_SIZE, EMBED_SIZE)

        layer = nn.TransformerEncoderLayer(
            d_model=EMBED_SIZE,
            nhead=HEADS,
            dim_feedforward=128,
            batch_first=True
        )

        self.transformer = nn.TransformerEncoder(
            layer,
            num_layers=LAYERS
        )

        self.output = nn.Linear(EMBED_SIZE, vocab_size)

    def forward(self, x):
        batch, length = x.shape

        positions = torch.arange(length, device=x.device)

        x = self.embedding(x) + self.position(positions)

        # Prevent the model from seeing future words
        mask = torch.triu(
            torch.ones(length, length, device=x.device, dtype=torch.bool),
            diagonal=1
        )

        x = self.transformer(x, mask=mask)
        return self.output(x)


model = MyAI().to(DEVICE)
optimizer = torch.optim.AdamW(model.parameters(), lr=0.001)

print("\nStarting Transformer training...")

for epoch in range(EPOCHS):
    model.train()

    indices = torch.randperm(len(inputs))
    total_loss = 0

    for start in range(0, len(inputs), BATCH_SIZE):
        batch_indices = indices[start:start + BATCH_SIZE]

        x = inputs[batch_indices].to(DEVICE)
        y = targets[batch_indices].to(DEVICE)

        predictions = model(x)

        loss = F.cross_entropy(
            predictions.reshape(-1, vocab_size),
            y.reshape(-1)
        )

        optimizer.zero_grad()
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        optimizer.step()

        total_loss += loss.item()

    if epoch % 20 == 0:
        average_loss = total_loss / (
            (len(inputs) + BATCH_SIZE - 1) // BATCH_SIZE
        )
        print(f"Epoch {epoch}: Loss {average_loss:.4f}")

# Save everything needed to use the model
torch.save({
    "model": model.state_dict(),
    "vocabulary": vocabulary,
    "block_size": BLOCK_SIZE,
    "embed_size": EMBED_SIZE,
    "heads": HEADS,
    "layers": LAYERS
}, "word_ai.pth")

print("\nTRANSFORMER TRAINING COMPLETE!")
print("Saved as word_ai.pth")
