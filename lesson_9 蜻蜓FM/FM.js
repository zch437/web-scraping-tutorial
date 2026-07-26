const crypto = require('crypto');

// 接收 Python 传过来的 频道ID、音频ID
const cid = process.argv[2];
const audioId = process.argv[3];

// 固定参数（你网站真实参数，本来就是空）
const access_token = "";
const qingting_id = "";
const domain = "https://audio.qtfm.cn";
const SECRET_KEY = "7l8CZ)SgZgM_bkrw";

// 生成签名地址
function getAudioUrl(e, t) {
    if (e && t) {
        const params = {
            access_token: access_token,
            device_id: "MOBILESITE",
            qingting_id: qingting_id,
            t: Date.now()
        };

        let s = `/audiostream/redirect/${e}/${t}`;
        const queryStr = new URLSearchParams(params).toString();
        if (queryStr) s += "?" + queryStr;

        const sign = crypto.createHmac('md5', SECRET_KEY).update(s).digest('hex');
        return domain + s + "&sign=" + sign;
    }
    return "";
}

// 输出给 Python
console.log(getAudioUrl(cid, audioId));