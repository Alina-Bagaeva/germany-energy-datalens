const Dataset = require('libs/dataset/v2');

const rows = Dataset.getDatasetRows({datasetName: 'energy'})
    .filter((row) => row.chart === 'capacity');

const seriesOrder = ['2025 (факт)', '2030 (цель)'];

const colors = {
    '2025 (факт)': '#0B2545',
    '2030 (цель)': '#D98E04',
};

const orderByX = new Map(rows.map((row) => [row.x, Number(row.x_order)]));
const xCategories = [...new Set(rows.map((row) => row.x))]
    .sort((left, right) => orderByX.get(left) - orderByX.get(right));

const seriesNames = seriesOrder.filter((name) =>
    rows.some((row) => row.series === name)
);

const totalFor = (seriesName) =>
    rows
        .filter((row) => row.series === seriesName)
        .reduce((sum, row) => sum + Number(row.value), 0);

const actualTotal = totalFor('2025 (факт)');
const targetTotal = totalFor('2030 (цель)');
const gap = targetTotal - actualTotal;

const num = (value, digits = 1) => {
    const factor = 10 ** digits;
    const rounded = Math.round(value * factor) / factor;
    return rounded.toFixed(digits).replace('.', ',').replace(/,0+$/, '');
};

const title = {
    text: `Солнцу и ветру до 2030 года не хватает ${num(gap)} ГВт`,
};

module.exports = {
    chart: {
        margin: {left: 10, right: 10, top: 10, bottom: 10},
    },
    title,
    legend: {
        enabled: true,
        position: 'bottom',
        align: 'left',
        justifyContent: 'start',
    },
    series: {
        data: seriesNames.map((seriesName) => ({
            type: 'bar-x',
            name: seriesName,
            color: colors[seriesName],
            dataLabels: {enabled: true},
            data: xCategories.map((x, index) => {
                const row = rows.find((candidate) =>
                    candidate.series === seriesName && candidate.x === x
                );

                return row
                    ? {x: index, y: Number(row.value), label: num(Number(row.value))}
                    : null;
            }).filter(Boolean),
        })),
    },
    xAxis: {
        type: 'category',
        categories: xCategories,
        lineVisible: false,
        grid: {enabled: false},
    },
    yAxis: [
        {
            lineVisible: false,
            grid: {enabled: false},
            labels: {enabled: false},
        },
    ],
};
