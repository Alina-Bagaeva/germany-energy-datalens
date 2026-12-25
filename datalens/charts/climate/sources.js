const {buildSource} = require('libs/dataset/v2');

module.exports = {
    energy: buildSource({
        datasetId: Editor.getId('energyDataset'),
        columns: ['chart', 'series', 'x', 'x_order', 'value', 'unit'],
    }),
};
