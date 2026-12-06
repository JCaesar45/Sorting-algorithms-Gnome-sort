function gnomeSort(a) {
  const size = a.length;
  let i = 1;
  let j = 2;

  while (i < size) {
    if (a[i - 1] <= a[i]) {
      i = j;
      j = j + 1;
    } else {
      // swap a[i-1] and a[i]
      const temp = a[i - 1];
      a[i - 1] = a[i];
      a[i] = temp;

      i = i - 1;
      if (i === 0) {
        i = j;
        j = j + 1;
      }
    }
  }

  return a;
}
