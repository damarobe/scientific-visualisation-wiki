# Coding exercise · preserve short events

A sensor records 32 samples at one-second intervals. One sample contains a brief excursion. Predict what happens when you retain every fourth sample. Run this pure Python example locally, or edit and run it in the browser (first launch loads the bundled Python runtime).

<textarea id="code" rows="12" style="width:100%" aria-label="Python exercise">signal = [10] * 32
signal[13] = 50
width = 4
for start in range(0, len(signal), width):
    block = signal[start:start + width]
    print(start, block[0], sum(block)/len(block), max(block))</textarea>
<button id="run" type="button">Run Python</button>
<pre id="result" aria-live="polite"></pre>

Change the spike index to 12, then 15. Explain why the maximum survives all three runs. Extend the loop to return the timestamp of the maximum within each window. What information is lost when two samples tie?

[Compare the interactive envelope](../tutorials/l7.md)
