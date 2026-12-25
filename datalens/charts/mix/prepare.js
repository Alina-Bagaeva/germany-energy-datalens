const Dataset = require('libs/dataset/v2');

const rows = Dataset.getDatasetRows({datasetName: 'energy'})
    .filter((row) => row.chart === 'mix');

const seriesOrder = [
    'Бурый уголь',
    'Каменный уголь',
    'Природный газ',
    'Атомная энергия',
    'ВИЭ',
    'Прочие',
];

const colors = {
    'Бурый уголь': '#8C5A3C',
    'Каменный уголь': '#4C5660',
    'Природный газ': '#DE8B2D',
    'Атомная энергия': '#8B6BB1',
    'ВИЭ': '#2A9D8F',
    'Прочие': '#C2CBD4',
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
        text: 'Валовая генерация электроэнергии по источникам, 2021–2025',
    },
    legend: {enabled: true},
    series: {
        data: seriesNames.map((seriesName) => ({
            type: 'bar-x',
            name: seriesName,
            color: colors[seriesName],
            stacking: 'percent',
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
        {title: {text: 'Доля, %'}},
    ],
};
