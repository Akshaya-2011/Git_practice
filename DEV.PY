<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Interactive Task Counter</title>
  <style>
    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: system-ui, -apple-system, sans-serif;
    }

    body {
      display: flex;
      justify-content: center;
      align-items: center;
      min-height: 100vh;
      background-color: #f4f4f9;
      color: #333;
    }

    .card {
      background: #ffffff;
      padding: 2rem;
      border-radius: 12px;
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
      text-align: center;
      width: 300px;
    }

    h1 {
      font-size: 1.5rem;
      margin-bottom: 1rem;
    }

    .count {
      font-size: 3rem;
      font-weight: bold;
      color: #2563eb;
      margin: 1rem 0;
    }

    .buttons {
      display: flex;
      gap: 0.5rem;
      justify-content: center;
    }

    button {
      padding: 0.6rem 1.2rem;
      font-size: 1rem;
      border: none;
      border-radius: 6px;
      cursor: pointer;
      transition: background-color 0.2s;
      color: white;
    }

    #decrease { background-color: #ef4444; }
    #decrease:hover { background-color: #dc2626; }

    #reset { background-color: #6b7280; }
    #reset:hover { background-color: #4b5563; }

    #increase { background-color: #10b981; }
    #increase:hover { background-color: #059669; }
  </style>
</head>
<body>

  <div class="card">
    <h1>Counter</h1>
    <div class="count" id="count-display">0</div>
    <div class="buttons">
      <button id="decrease">-</button>
      <button id="reset">Reset</button>
      <button id="increase">+</button>
    </div>
  </div>

  <script>
    let count = 0;
    const display = document.getElementById('count-display');

    document.getElementById('increase').addEventListener('click', () => {
      count++;
      display.textContent = count;
    });

    document.getElementById('decrease').addEventListener('click', () => {
      count--;
      display.textContent = count;
    });

    document.getElementById('reset').addEventListener('click', () => {
      count = 0;
      display.textContent = count;
    });
  </script>

</body>
</html>