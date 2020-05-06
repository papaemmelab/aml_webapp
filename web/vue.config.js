const path = require('path')

module.exports = {
  assetsDir: process.env.NODE_ENV === 'production' ? '../static' : '',
  outputDir: path.resolve(__dirname, '../api/templates'),
}
