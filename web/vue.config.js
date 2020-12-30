const path = require('path')

module.exports = {
  outputDir: path.resolve(__dirname, '../api/templates'),
  assetsDir: process.env.NODE_ENV === 'production' ? 'static' : '',
  publicPath:
    process.env.NODE_ENV === 'production' && process.env.VERSION === '1.0.0'
      ? '/aml_webapp/'
      : '/',
}
