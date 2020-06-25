const path = require('path')

module.exports = {
  outputDir: path.resolve(__dirname, '../api/templates'),
  assetsDir:
    process.env.NODE_ENV === 'production'
      ? process.env.GITHUB_PAGES === 'true'
        ? 'static'
        : '../static'
      : '',
  publicPath:
    process.env.NODE_ENV === 'production' && process.env.GITHUB_PAGES === 'true'
      ? '/aml_webapp/'
      : '/',
}
