function isphone(poneInput) {
    var myreg = /^[1][3,4,5,7,8][0-9]{9}$/;
    if (!myreg.test(poneInput)) {
        return false;
    } else {
        return true;
    }
}

function yanzhengma(val, phone) {
    if (phone.replace(/\s/g, '') != "") {
        if (isphone(phone) == true) {
            var p = {};
            p.phone = phone;
            p.regtype = "yanzhengma";
            $.post("/register.ashx", p, function (r) {
                if (r == "success") {
                    settime(val);
                }
                else if (r == "black") {
                    alert("账户存在异常，请联系管理员");
                }
                else if (r == "exist") {
                    alert("手机号码已经存在");
                }

                else if (r == "failed") {
                    alert("发送失败，请刷新后再试");
                }
            });
        }
        else {
            alert("手机号码输入有误");
        }
    } else {
        alert("请输入手机号码");
    }
}

function yanzhengma2(val, phone) {
    if (phone.replace(/\s/g, '') != "") {
        if (isphone(phone) == true) {
            var p = {};
            p.phone = phone;
            p.regtype = "yanzhengma2";
            $.post("/register.ashx", p, function (r) {
                if (r == "success") {
                    settime(val);
                }
                else if (r == "black") {
                    alert("账户存在异常，请联系管理员");
                }
                else if (r == "nophone") {
                    alert("该手机号码不存在，请先注册");
                }
                else if (r == "shenhe") {
                    alert("账户正在审核中，请耐心等待。");
                }
                else if (r == "nopass") {
                    alert("账户没有通过审核，请联系管理员");
                }
                else if (r == "failed") {
                    alert("发送失败，请刷新后再试");
                }
            });
        }
        else {
            alert("手机号码输入有误");
        }
    } else {
        alert("请输入手机号码");
    }
}


function yanzhengma3(val, phone, phone2, uphone) {
    if (phone.replace(/\s/g, '') != "") {
        if (isphone(phone) == true) {
            if (phone != phone2) {
                var p = {};
                p.phone = phone;
                p.regtype = "yanzhengma3";
                $.post("/register.ashx", p, function (r) {
                    if (r == "success") {
                        $("#" + uphone).attr("disabled", "true");
                        settime(val);
                    }
                    else if (r == "black") {
                        alert("账户存在异常，请联系管理员");
                    }
                    else if (r == "exitphone") {
                        alert("该手机号码已注册存在");
                    }

                    else if (r == "failed") {
                        alert("发送失败，请刷新后再试");
                    }
                });
            }
            else {
                alert("新手机号码和原手机号码相同");
            }
        }
        else {
            alert("手机号码输入有误");
        }
    } else {
        alert("请输入手机号码");
    }
}
var countdown = 60;
function settime(val) {
    if (countdown == 0) {
        val.removeAttribute("disabled");
        val.value = "重新发送";
        countdown = 60;
        return;
    } else {
        val.setAttribute("disabled", true);
        val.value = "重新发送(" + countdown + ")";
        countdown--;
    }
    setTimeout(function () {
        settime(val)
    }, 1000)
}


function smslogin(iptphone2, code, cstatement, url) {

    if (iptphone2 != '' && code != '') {
        if (cstatement == 1) {
            var p = {};
            p.mphone = iptphone2;
            p.mcode = code;
            p.regtype = "smslogin";
            $.post("/register.ashx", p, function (r) {
                if (r == "checkphone") {
                    alert('该手机号不存在，请核对后再试');
                }
                else if (r == "black") {
                    alert("账户存在异常，请联系管理员");
                }
                else if (r == "shenhe") {
                    alert("账户正在审核中，请耐心等待。");
                }
                else if (r == "nopass") {
                    alert("账户没有通过审核，请联系管理员");
                }
                else if (r == "errorcode") {
                    alert("手机验证码输入有误");
                }
                else if (r == "timeout") {
                    alert("手机验证码已超时，请刷新后重试");
                }
                else if (r == "success") {
                    window.location.href = url;
                }
                else if (r == "nocode") {
                    alert("请先获取手机验证码");
                }
                else if (r == "failed") {
                    alert("登录失败，请刷新后再试");
                }
            });
        }
        else {
            console.log(cstatement);
            alert("请阅读并勾选同意注册协议");
        }
    }
    else {
        alert("手机号码或验证码不能为空");
    }
}

function checkPasswordFormal(value) {
    var myreg = /(?!.*\s)(?!^[\u4e00-\u9fa5]+$)(?!^[0-9]+$)(?!^[A-z]+$)(?!^[^A-z0-9]+$)^.{8,16}$/;
    if (!myreg.test(value)) {
        return false;
    } else {
        return true;
    }
}


function UpdateRegSubmit(iptphone, ipt_pwd, ipt_name) {
    if (iptphone != "" && iptphone.replace(/\s/g, '') != "") {
        if (isphone(iptphone) == true) {
            if (ipt_pwd != "" && ipt_pwd.replace(/\s/g, '') != "") {
                if (ipt_pwd.length > 5 && ipt_pwd.length < 17) {
                    if (ipt_name != "" && ipt_name.replace(/\s/g, '') != "") {
                        var p = {};
                        p.iptphone = iptphone;
                        p.ipt_pwd = ipt_pwd;
                        p.ipt_name = ipt_name;
                        p.regtype = "UpdateReg";
                        $.post("/register.ashx", p, function (r) {
                            if (r == "success") {
                                alert("修改成功");
                                window.location.reload();
                            }
                            if (r == "phoneexist") {
                                alert("手机号码已经存在");
                            }
                            if (r == "failed") {
                                alert("提交失败，请刷新后再试");
                            }
                        });
                    }
                    else {
                        alert("请输入姓名");
                    }
                }
                else {
                    alert("密码长度为6--16位之间");
                }
            }
            else {
                alert("请输入密码");
            }
        }
        else {
            alert("手机号码格式输入有误");
        }
    }
    else {
        alert("请输入手机号码");
    }
}

function zxaccount() {
    var p = {};
    p.regtype = "zxaccount";
    $.post("/register.ashx", p, function (r) {
        if (r == "success") {
            alert("注销操作已完成");
            window.location.reload();
        }
        else if (r == "failed") {
            alert("提交失败，请刷新后再试");
        }
    });
}
function RegSubmit(iptphone, ipt_code, ipt_pwd, ipt_name,ipt_company,sel_countries, cstatement, redurl) {
    if (iptphone != "" && iptphone.replace(/\s/g, '') != "") {
        if (ipt_code != "" && ipt_code.replace(/\s/g, '') != "") {
            if (ipt_pwd != "" && ipt_pwd.replace(/\s/g, '') != "") {
                if (ipt_name != "" && ipt_name.replace(/\s/g, '') != "") {

                    if (ipt_pwd.length > 5 && ipt_pwd.length < 17) {
                        if (cstatement == 1) {
                            var p = {};
                            p.iptphone = iptphone;
                            p.ipt_code = ipt_code;
                            p.ipt_pwd = ipt_pwd;
                            p.ipt_name = ipt_name;
                            p.ipt_company = ipt_company;
                            p.sel_countries = sel_countries;
                            p.regtype = "register";
                            $.post("/register.ashx", p, function (r) {
                                if (r == "success") {
                                    alert("注册成功");
                                    window.location.href = redurl;
                                }
                                if (r == "phoneexist") {
                                    alert("手机号码已经存在");
                                }
                                if (r == "errorcode") {
                                    alert("手机验证码填写有误");
                                }
                                if (r == "timeout") {
                                    alert("手机验证码填写已超时");
                                }

                                if (r == "failed") {
                                    alert("提交失败，请刷新后再试");
                                }
                            });
                        }
                        else {
                            console.log(cstatement);
                            alert("请阅读并勾选同意注册协议");
                        }

                    } else {
                        alert("密码长度为6--16位之间");
                    }

                }
                else {
                    alert("请输入姓名");
                }
            }
            else {
                alert("请输入密码");
            }
        }
        else {
            alert("请输入手机验证码");
        }
    }
    else {
        alert("请输入手机号码");
    }
}



function userlogin(iptphone, iptpassword, cstatement, redurl) {
    if (iptphone != '' && iptpassword != '') {
        if (isphone(iptphone) == true) {
            if (cstatement == 1) {
                var p = {};
                p.phone = iptphone;
                p.password = iptpassword;
                p.regtype = "userlogin";
                $.post("/register.ashx", p, function (r) {
                    if (r == "success") {
                        alert("登录成功");
                        window.location.href = redurl;
                    }
                    else if (r == "black") {
                        alert("账户存在异常，请联系管理员");
                    }
                    else if (r == "shenhe") {
                        alert("账户正在审核中，请耐心等待。");
                    }
                    else if (r == "nopass") {
                        alert("账户没有通过审核，请联系管理员");
                    }
                    else if (r == "failed") {
                        alert("用户名或密码输入有误");
                    }
                });
            }
            else {
                console.log(cstatement);
                alert("请阅读并勾选同意注册协议");
            }
        }
        else {
            alert("手机号码输入有误");
        }
    }
    else {
        alert("手机号码和密码不能为空");
    }
}