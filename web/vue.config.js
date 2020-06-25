const path = require('path')

// Use for flask
module.exports = {
  assetsDir: process.env.NODE_ENV === 'production' ? '../static' : '',
  outputDir: path.resolve(__dirname, '../api/templates'),
}

// Use for Github Pages
// module.exports = {
//   outputDir: path.resolve(__dirname, '../api/templates'),
//   assetsDir: process.env.NODE_ENV === 'production' ? 'static' : '',
//   publicPath: process.env.NODE_ENV === 'production' ? '/aml_webapp/' : '/',
// }
