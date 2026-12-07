export interface Product { id: string; name: string; base: number }
export interface Catalog {
  products: Product[];
  cases: Record<string, number>;
  straps: Record<string, number>;
  engraving: number;
}
export interface Selection { productId: string; caseKey: string; strapKey: string; engraved: boolean }

export function quote(catalog: Catalog, sel: Selection): number {
  const product = catalog.products.find(p => p.id === sel.productId);
  const caseCost = catalog.cases[sel.caseKey];
  const strapCost = catalog.straps[sel.strapKey];
  if (!product || caseCost === undefined || strapCost === undefined) {
    throw new RangeError("Unknown product, case or strap");
  }
  return product.base + caseCost + strapCost + (sel.engraved ? catalog.engraving : 0);
}

export async function fetchCatalog(base = ""): Promise<Catalog> {
  const res = await fetch(`${base}/api/products`);
  if (!res.ok) throw new Error(`Catalog request failed: ${res.status}`);
  return (await res.json()) as Catalog;
}
