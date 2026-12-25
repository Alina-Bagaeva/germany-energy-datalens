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

module.exports = {
    chart: {
        margin: {left: 10, right: 10, top: 10, bottom: 10},
    },
    title: {
        text: 'Мощности солнечной и ветровой генерации: 2025 и цель 2030',
    },
    legend: {enabled: true},
    series: {
        data: seriesNames.map((seriesName) => ({
            type: 'bar-x',
            name: seriesName,
            color: colors[seriesName],
            data: xCategories.map((x, index) => {
                const row = rows.find((candidate) =>
                    candidate.series === seriesName && candidate.x === x
                );

                return row ? {x: index, y: Number(row.value)} : null;
            }).filter(Boolean),
        })),
    },
    xAxis: {
        type: 'category',
        categories: xCategories,
        title: {text: 'Технология'},
    },
    yAxis: [
        {title: {text: 'ГВт'}},
    ],
};
