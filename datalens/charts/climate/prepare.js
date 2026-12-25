const Dataset = require('libs/dataset/v2');

const rows = Dataset.getDatasetRows({datasetName: 'energy'})
    .filter((row) => row.chart === 'climate');

const seriesOrder = ['Факт / цель', 'Прогноз (данные 2026)'];

const colors = {
    'Факт / цель': '#0B2545',
    'Прогноз (данные 2026)': '#D98E04',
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
        text: 'Выбросы парниковых газов: факт, цели и прогноз до 2045 г.',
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
        title: {text: 'Год'},
    },
    yAxis: [
        {title: {text: 'млн т CO₂-экв.'}},
    ],
};
