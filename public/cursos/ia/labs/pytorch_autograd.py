"""Regresión lineal mínima para observar forward, loss, backward y update."""
import torch
from torch import nn

torch.manual_seed(7)
device = "cuda" if torch.cuda.is_available() else "cpu"
x = torch.linspace(-2, 2, 256, device=device).unsqueeze(1)
y = 3.25 * x - 0.7 + 0.15 * torch.randn_like(x)

model = nn.Linear(1, 1).to(device)
loss_fn = nn.MSELoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.08)

for epoch in range(300):
    optimizer.zero_grad()
    prediction = model(x)
    loss = loss_fn(prediction, y)
    loss.backward()
    optimizer.step()
    if epoch % 50 == 0:
        print(f"epoch={epoch:03d} loss={loss.item():.5f}")

weight = model.weight.item()
bias = model.bias.item()
print(f"device={device}; estimación y={weight:.3f}x + {bias:.3f}")
