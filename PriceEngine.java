import java.math.BigDecimal;
import java.util.Map;

public final class PriceEngine {
    private static final Map<String, Integer> BASE = Map.of("nocturne", 4200, "halcyon", 5600, "equinox", 7800);
    private static final Map<String, Integer> CASES = Map.of("Steel", 0, "Titanium", 900, "Rose gold", 1800);
    private static final Map<String, Integer> STRAPS = Map.of("Leather", 0, "Mesh", 300, "Alligator", 650);
    private static final int ENGRAVING = 150;

    public static BigDecimal quote(String product, String casing, String strap, boolean engraved) {
        Integer b = BASE.get(product), c = CASES.get(casing), s = STRAPS.get(strap);
        if (b == null || c == null || s == null) {
            throw new IllegalArgumentException("Unknown product, case or strap");
        }
        return BigDecimal.valueOf((long) b + c + s + (engraved ? ENGRAVING : 0));
    }

    public static void main(String[] args) {
        System.out.println(quote("halcyon", "Rose gold", "Alligator", true));
    }
}
