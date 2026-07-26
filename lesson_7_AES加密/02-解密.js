// 引入crypto-js包
var cryptojs = require("crypto-js");

// 把逆向出来的内容，替换为cryptojs
var d = {a: cryptojs}

function b(t) {
            var f = d.a.enc.Utf8.parse("jo8j9wGw%6HbxfFn")
            var m = d.a.enc.Utf8.parse("0123456789ABCDEF")
            var e = d.a.enc.Hex.parse(t)
              , n = d.a.enc.Base64.stringify(e)
              , a = d.a.AES.decrypt(n, f, {
                iv: m,
                mode: d.a.mode.CBC,
                padding: d.a.pad.Pkcs7
            })
              , r = a.toString(d.a.enc.Utf8);
            return r.toString()
        }

arg = process.argv[2]

r = b(arg)
console.log(r);