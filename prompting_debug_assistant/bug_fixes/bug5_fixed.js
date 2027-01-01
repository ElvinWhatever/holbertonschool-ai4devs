function getTemperatureStats(temps) {
    const highest = Math.max(...temps);
    const lowest = Math.min(...temps);
    const total = temps.reduce((sum, val) => sum + val, 0);
    const average = total / temps.length;

    return {
        highest: highest,
        lowest: lowest,
        average: average
    };
}

const weeklyTemps = [18, 21, 19, 24, 22];
console.log(getTemperatureStats(weeklyTemps));
