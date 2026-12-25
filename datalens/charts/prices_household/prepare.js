const Dataset = require('libs/dataset/v2');

const rows = Dataset.getDatasetRows({datasetName: 'energy'})
    .filter((row) => row.chart === 'prices_household');

const orderByX = new Map(rows.map((row) => [row.x, Number(row.x_order)]));
const xCategories = [...new Set(rows.map((row) => row.x))]
    .sort((left, right) => orderByX.get(left) - orderByX.get(right));

const data = xCategories.map((x, index) => {
    const row = rows.find((candidate) => candidate.series === 'Домохозяйства' && candidate.x === x);
    return row ? {x: index, y: Number(row.value)} : null;
}).filter(Boolean);

module.exports = {
    chart: {
        margin: {left: 10, right: 10, top: 10, bottom: 10},
    },
    title: {
        text: 'Цены на электроэнергию для домохозяйств, ц/кВт·ч',
    },
    legend: {enabled: false},
    series: {
        data: [{
            type: 'bar-x',
            name: 'Домохозяйства',
            color: '#1B7F79',
            data,
        }],
    },
    xAxis: {
        type: 'category',
        categories: xCategories,
        title: {text: 'Год'},
    },
    yAxis: [
        {title: {text: 'ц/кВт·ч'}},
    ],
};
