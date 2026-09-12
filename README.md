<h1 align="center">⚡ Exponential Search</h1>

<p align="center">
  <i>An animated, beginner-friendly walkthrough of the Exponential Search algorithm with two Python implementations.</i>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Algorithm-Searching-4472C4?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Difficulty-Beginner-3fb950?style=for-the-badge"/>
</p>

---

## 📽️ Visual Walkthrough

Exponential Search works in two phases: it **doubles an index** (1, 2, 4, 8, …) to quickly find a range that must contain the target, then runs a **Binary Search inside just that range**.

<p align="center">
  <img src="exponential_search_demo.gif" alt="Exponential Search animated walkthrough" width="680"/>
</p>

> 🔵 Blue = explored range / active binary-search window · 🟡 Amber = element currently checked · 🟢 Green = found

---

## ⚙️ How It Works

1. Check `arr[0]` directly — if it matches, return `0`.
2. Starting at `index = 1`, keep doubling (`index *= 2`) as long as `arr[index] <= target`.
3. Once `arr[index] > target` (or the end of the array is reached), the target must lie between `index // 2` and `min(index, n - 1)`.
4. Run a standard **Binary Search** on just that range.

> ⚠️ Requires **sorted** data, like Binary, Ternary, and Jump Search.

---

## ⏱️ Complexity

| Case | Time | Space |
|---|---|---|
| Best | `O(1)` | `O(1)` |
| Average / Worst | `O(log n)` | `O(1)` |

Exponential Search matches Binary Search's `O(log n)` overall, but is especially useful when the target is likely to be **near the start** of a large (or unbounded) sorted array, since it doesn't need to know the array's length in advance.

---

## 🐍 Implementation

**Function-based:**
```python
def binary_search(arr, left, right, target):
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def exponential_search(arr, target):
    n = len(arr)

    if arr[0] == target:
        return 0

    index = 1
    while index < n and arr[index] <= target:
        index *= 2

    return binary_search(arr, index // 2, min(index, n - 1), target)


arr = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
exponential_search(arr, 16)
```

**Object-oriented:**
```python
class ExponentialSearch:
    def __init__(self, arr):
        self.arr = arr
        self.n = len(arr)

    def binary_search(self, left, right, target):
        while left <= right:
            mid = left + (right - left) // 2
            if self.arr[mid] == target:
                return mid
            elif self.arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1

    def search(self, target):
        if self.arr[0] == target:
            return 0

        index = 1
        while index < self.n and self.arr[index] <= target:
            index *= 2

        return self.binary_search(index // 2, min(index, self.n - 1), target)
```

> 💡 Full file: [`exponential_search.py`](./exponential_search.py)

---

## ▶️ Run It

```bash
git clone https://github.com/zain-cs/5-Exponential-Search.git
cd 5-Exponential-Search
python exponential_search.py
```

---

## 🔁 Where Exponential Search Fits

| | Binary Search | Jump Search | Exponential Search |
|---|---|---|---|
| Time complexity | `O(log n)` | `O(√n)` | `O(log n)` |
| Needs array length upfront | Yes | Yes | No |
| Best for | General sorted arrays | Forward-only access | Unbounded / very large sorted data, target near the start |

---

## 🗺️ Part of a DSA Series

📌 [Linear Search](https://github.com/zain-cs/1-Linear-Search) → [Binary Search](https://github.com/zain-cs/2-Binary-Search) → [Ternary Search](https://github.com/zain-cs/3-Ternary-Search) → [Jump Search](https://github.com/zain-cs/4-Jump-Search) → **Exponential Search** → more to come as I work through DSA.

---

<p align="center">
  Made with 🐍 by <a href="https://github.com/zain-cs">Muhammad Zain ul Abidin</a>
</p>
