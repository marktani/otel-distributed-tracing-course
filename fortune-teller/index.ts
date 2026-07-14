import './otel';

import express, { Request, Response } from 'express';
import { context, trace } from '@opentelemetry/api';

const app = express();
const port = 3000;

const fortunes: Record<number, string> = {
  1: "A small roll, but a big start. Stay humble.",
  2: "Balance is key. Two heads are better than one.",
  3: "Good things come in threes. Watch your back.",
  4: "Stability is your friend today.",
  5: "High energy! Take a risk.",
  6: "The jackpot! Great wealth is coming your way."
};

app.get('/fortune', (req: Request, res: Response) => {
  const diceParam = req.query.dice;
  const diceValue = Number(diceParam);

  if (typeof diceParam !== 'string' || !Number.isInteger(diceValue) || diceValue < 1 || diceValue > 6) {
    const span = trace.getSpan(context.active());
    if (span) {
      span.setAttribute('dice', typeof diceParam === 'string' ? diceParam : String(diceParam));
      span.setAttribute('error', true);
    }
    res.status(400).json({ error: 'Bad Request: invalid dice roll' });
    return;
  }

  const span = trace.getSpan(context.active());
  if (span) {
    span.setAttribute('dice', diceValue);
  }

  // Mystery: make it slow if the roll is 1
  if (diceValue === 1) {
    setTimeout(() => {
      res.json({ fortune: fortunes[1] });
    }, 3000);
    return;
  }

  const fortune = fortunes[diceValue] || "The future is cloudy.";
  res.json({ fortune });
});

app.listen(port, () => {
  console.log(`fortune-teller listening at http://localhost:${port}`);
});