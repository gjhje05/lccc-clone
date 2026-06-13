function SaveFeedback(name, email, phone, content, company) {
    var hasname = /\d/.test(name);
    if (name != null && name.replace(/\s/g, '') != "" && phone != null && phone.replace(/\s/g, '') != "" && company != null && company.replace(/\s/g, '') != "") {

        if (hasname) {
            failFun("请填写正确的姓名");
        }
        else {
            if (isphone(phone) == true) {
                if (email == "" || checkemail(email) == true) {
                    var p = {};
                    p.name = name;
                    p.email = email;
                    p.phone = phone;
                    p.content = content;
                    p.company = company;
                    $.post("/fapply.ashx", p, function (r) {
                        if (r == "success") {
                            successFun("提交成功");
                        }
                        if (r == "failed") {
                            failFun("提交失败，请刷新后再试");
                        }
                    });
                }
                else {
                    failFun("邮件格式输入有误");
                }
            }
            else {
                failFun("请填写有效的手机号码");
            }
        }


    }
    else {
        failFun("加 * 不能为空！");
    }
}
function SaveFeedback2(name, email, phone, content, company) {
    var hasname = /\d/.test(name);
    if (name != null && name.replace(/\s/g, '') != "" && phone != null && phone.replace(/\s/g, '') != "") {

        if (hasname) {
            failFun("请填写正确的姓名");
        }
        else {
            if (isphone(phone) == true) {
                if (email == "" || checkemail(email) == true) {
                    var p = {};
                    p.name = name;
                    p.email = email;
                    p.phone = phone;
                    p.content = content;
                    p.company = company;
                    $.post("/fapply.ashx", p, function (r) {
                        if (r == "success") {
                            successFun("提交成功");
                        }
                        if (r == "failed") {
                            failFun("提交失败，请刷新后再试");
                        }
                    });
                }
                else {
                    failFun("邮件格式输入有误");
                }
            }
            else {
                failFun("请填写有效的手机号码");
            }
        }


    }
    else {
        failFun("加 * 不能为空！");
    }
}
function checkemail(stremail) {
    //对电子邮件的验证
    var myreg = /^([a-zA-Z0-9]+[_|\_|\.]?)*[a-zA-Z0-9]+@([a-zA-Z0-9]+[_|\_|\.]?)*[a-zA-Z0-9]+\.[a-zA-Z]{2,3}$/;
    if (!myreg.test(stremail)) {
        return false;
    }
    else {
        return true;
    }
}
function checkmobile(phone) {
    var reg = /^1[3|4|5|7|8][0-9]\d{4,8}$/;
    if (!reg.test($.trim(phone))) {
        return false;
    } else {
        return true;
    }
}

function isphone(poneInput) {
    var myreg = /^[1][3,4,5,7,8][0-9]{9}$/;
    if (!myreg.test(poneInput)) {
        return false;
    } else {
        return true;
    }
}
