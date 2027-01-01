function applyDiscount(price, discountPercent) {
    if (price < 0 || discountPercent < 0) {
        return 0;
    }
    const discountAmount = (price * discountPercent) / 100;
    const finalPrice = price - discountAmount;
    return finalPrice;
}

const originalPrice = 120;
const discount = 25;
console.log("Final price:", applyDiscount(originalPrice, discount));
