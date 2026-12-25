const Dataset = require('libs/dataset/v2');

const rows = Dataset.getDatasetRows({datasetName: 'energy'})
    .filter((row) => row.chart === 'prices_wholesale');

const orderByX = new Map(rows.map((row) => [row.x, Number(row.x_order)]));
const xCategories = [...new Set(rows.map((row) => row.x))]
    .sort((left, right) => orderByX.get(left) - orderByX.get(right));

const data = xCategories.map((x, index) => {
    const row = rows.find((candidate) => candidate.series === 'Оптовый рынок' && candidate.x === x);
    return row ? {x: index, y: Number(row.value)} : null;
}).filter(Boolean);

module.exports = {
    chart: {
        margin: {left: 10, right: 10, top: 10, bottom: 10},
    },
    title: {
        text: 'Оптовые цены на электроэнергию, €/МВт·ч',
    },
    legend: {enabled: false},
    series: {
        data: [{
            type: 'line',
            name: 'Оптовый рынок',
            color: '#D98E04',
            data,
        }],
    },
    xAxis: {
        type: 'category',
        categories: xCategories,
        title: {text: 'Период'},
    },
    yAxis: [
        {title: {text: '€/МВт·ч'}},
    ],
};
