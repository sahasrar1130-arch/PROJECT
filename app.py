from flask import Flask, request
import time

app = Flask(__name__)

def bubble(arr):
    start = time.time()
    for i in range(len(arr)):
        for j in range(len(arr)-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return time.time() - start

def merge(arr):
    start = time.time()
    arr.sort()
    return time.time() - start

@app.route("/", methods=["GET","POST"])
def home():
    if request.method == "POST":
        nums = request.form["nums"]
        arr = list(map(int, nums.split(",")))

        b = bubble(arr.copy())
        m = merge(arr.copy())

        return f"""
        <h2>Results</h2>
        Bubble Sort Time: {b} sec <br><br>
        Merge Sort Time: {m} sec
        """

    return '''
    <h2>Enter numbers (comma separated)</h2>
    <form method="POST">
        <input name="nums">
        <button>Compare</button>
    </form>
    '''

app.run(debug=True)
