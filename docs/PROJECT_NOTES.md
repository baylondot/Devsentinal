# Project implementation notes

- The initial UI includes seeded illustrative inventory records so the student can demonstrate CRUD and expiry tracking before training.
- The UI's simple overview expiry badge is a threshold indicator. The demand-informed risk page requires a trained model.
- The API prediction endpoint accepts lag and rolling features. The current form uses the entered average daily sales as a proxy for those features for a demo. This should be clearly explained during viva; it is not equivalent to a live transaction-history feature pipeline.
- The public dataset is used only for the ML benchmark. Inventory demo records are separate application data.
- The model artifact is intentionally not fabricated or pre-generated. Run the training script to create it.
