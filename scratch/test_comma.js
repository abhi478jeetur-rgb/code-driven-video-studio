const a = 1, b = (globalThis.useCanvasStore = "test"), c = 3;
console.log({ a, b, c, store: globalThis.useCanvasStore });
