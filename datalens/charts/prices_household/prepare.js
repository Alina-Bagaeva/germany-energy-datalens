const Dataset = require('libs/dataset/v2');

const rows = Dataset.getDatasetRows({datasetName: 'energy'})
    .filter((row) => row.chart === 'prices_household');

const orderByX = new Map(rows.map((row) => [row.x, Number(row.x_order)]));
const xCategories = [...new Set(rows.map((row) => row.x))]
    .sort((left, right) => orderByX.get(left) - orderByX.get(right));

const num = (value, digits = 1) => {
    const factor = 10 ** digits;
    const rounded = Math.round(value * factor) / factor;
    return rounded.toFixed(digits).replace('.', ',').replace(/,0+$/, '');
};

const data = xCategories.map((x, index) => {
    const row = rows.find((candidate) => candidate.series === 'Домохозяйства' && candidate.x === x);
    return row ? {x: index, y: Number(row.value), label: num(Number(row.value))} : null;
}).filter(Boolean);

const latestPoint = data[data.length - 1];
const latestYear = xCategories[xCategories.length - 1];

const title = {
    text: `Цена для домохозяйств — ${num(latestPoint.y)} ц/кВт·ч в ${latestYear} году`,
};

module.exports = {
    chart: {
        margin: {left: 10, right: 10, top: 10, bottom: 10},
    },
    title,
    legend: {enabled: false},
    series: {
        data: [{
            type: 'bar-x',
            name: 'Домохозяйства',
            color: '#0B2545',
            dataLabels: {enabled: true},
            data,
        }],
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
