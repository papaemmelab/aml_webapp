const path = require('path')
const HtmlWebpackPlugin = require('html-webpack-plugin')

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
  // configureWebpack: {
  //   plugins: [
  //     new HtmlWebpackPlugin({
  //       title: 'AML Calculator',
  //       apiUrl:
  //         process.env.GITHUB_PAGES === 'true'
  //           ? 'https://6wf76n8qil.execute-api.us-east-1.amazonaws.com/dev'
  //           : '',
  //     }),
  //   ],
  // },
  pages: {
    index: {
      entry: 'src/main.js',
      title: 'My Custom Title',
      apiUrl:
        process.env.GITHUB_PAGES === 'true'
          ? 'https://6wf76n8qil.execute-api.us-east-1.amazonaws.com/dev'
          : '',
    },
  },
}
