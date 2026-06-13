var popType=""
//采访预约
function interviewPop(obj){
    $(".interviewPop").show();
    $("#emailTwo").val($(obj).data("email"));
}

$(".interviewPop .popMask,.interviewPop .cont .close").click(function(){
    //关闭并重置表单
    $(".interviewPop").hide();
    resetInterviewFun()
})

$(".interviewPop .cont .sub").click(function(){
    var media=$(".interviewPop .cont .item input[name='media']").val()
    var phone=$(".interviewPop .cont .item input[name='phone']").val()
    var bg=$(".interviewPop .cont .item input[name='bg']").val()
    var theme=$(".interviewPop .cont .item input[name='theme']").val()
    var date=$(".interviewPop .cont .item input[name='date']").val()
    var interview=$(".interviewPop .cont .checkbox input[name='interview']:checked").parent().text()
    var msg=$(".interviewPop .cont .textarea").val()

    if (media=="") {
        layer.msg(jsText.mediaNameCheck)
        return false
    }

    if (phone=="") {
        layer.msg(jsText.contactInformationCheck)
        return false
    }

    if (bg=="") {
        layer.msg(jsText.interviewBackgroundCheck)
        return false
    }

    if (theme=="") {
        layer.msg(jsText.interviewThemeCheck)
        return false
    }

    if (date=="") {
        layer.msg(jsText.interviewTimeCheck)
        return false
    }

    if (interview=="") {
        layer.msg(jsText.interviewMethodCheck)
        return false
    }

    if (msg=="") {
        layer.msg(jsText.proposedInterviewQuestionsCheck)
        return false
    }
    var interviewTime = new Date(date).format("yyyy-MM-dd hh:mm:ss")
    var emailTwo = $("#emailTwo").val();
    $.ajax({
        url: localDomain + "/form/bookingSubmit",
        data:{
            mediaName: media,
            contact: phone,
            background: bg,
            theme: theme,
            method: interview,
            problem: msg,
            interviewTime: interviewTime,
            emailTwo: emailTwo
        },
        type: "post",
        dataType: "json",
        success: function (res) {
            if (res.success) {
                //关闭并重置表单
                $(".interviewPop").hide();
                resetInterviewFun()
                layer.msg(jsText.successfullySubmitted)
            }
        },
        error: function () {
            console.log("error");
        }
    });
})

function resetInterviewFun(){
    $(".interviewPop .cont .item input[name='media']").val("")
    $(".interviewPop .cont .item input[name='phone']").val("")
    $(".interviewPop .cont .item input[name='bg']").val("")
    $(".interviewPop .cont .item input[name='theme']").val("")
    $(".interviewPop .cont .item input[name='date']").val("")
    $(".interviewPop .cont .checkbox input[type='radio']").attr('checked',false)
    $(".interviewPop .cont .textarea").val("")
}

/** 采访预约结束 **/


// 业务咨询及单晶硅片弹窗
function sendMsg(type,obj){
    popType=type
    if (popType=="danjing") {
        $(".businessPop .cont .item.danjing").show();
        $(".businessPop .cont .item.qita").hide()
        $(".businessPop .cont .item.solu").hide()
    }else if(popType=="qita"){
        $(".businessPop .cont .item.danjing").hide();
        $(".businessPop .cont .item.solu").hide()
        $(".businessPop .cont .item.qita").show()
    }else if(popType=="solu"){
        $(".businessPop .cont .item.danjing").hide();
        $(".businessPop .cont .item.qita").hide()
        $(".businessPop .cont .item.solu").show()
    }
    $(".businessPop").show();
    $("#emailTwo").val($(obj).data("email"));
}

$(".businessPop .popMask,.businessPop .cont .close").click(function(){
    //关闭并重置表单
    $(".businessPop").hide();
    resetFormFun()
})

$(".businessPop .cont .sub").click(function(){
    //咨询需求
    var need=$(".businessPop .cont .checkbox input[name='need']:checked").parent().text()
    var cname=$(".businessPop .cont .item input[name='cname']").val()
    var name=$(".businessPop .cont .item input[name='name']").val()
    var tel=$(".businessPop .cont .item input[name='tel']").val()
    var mail=$(".businessPop .cont .item input[name='mail']").val()
    // 咨询类型
    var type=$(".businessPop .cont .checkbox input[name='type']:checked").parent().text()
    var contact=$(".businessPop .cont .checkbox input[name='contact']:checked").parent().text()
    //需求说明
    var cont=$(".businessPop .cont .qita .textarea").val()
    //咨询内容
    var contSolu=$(".businessPop .cont .solu .textarea").val()
    //需求说明
    var msg=$(".businessPop .cont .danjing .textarea").val()

    if (!need && popType=="danjing") {
        layer.msg(jsText.consultationNeedsCheck)
        return false
    }

    if (!cname && popType=="qita") {
        layer.msg(jsText.corporateNameCheck)
        return false
    }

    if (!name) {
        layer.msg(jsText.fullNameCheck)
        return false
    }

    if (!tel) {
        layer.msg(jsText.phoneCheck)
        return false
    }

    if (!mail) {
        layer.msg(jsText.mailboxCheck)
        return false
    }
    if (!type && popType=="qita") {
        layer.msg(jsText.consultationTypeCheck)
        return false
    }

    if (!contact && popType=="danjing") {
        layer.msg(jsText.returnVisitMethodCheck)
        return false
    }

    //需求说明
    var description = "";

    if (!cont && popType=="qita") {
        layer.msg(jsText.requirementDescriptionCheck)
        return false
    } else {
        description = cont;
    }
    if (!contSolu && popType=="solu") {
        layer.msg(jsText.consultationContentCheck)
        return false
    }

    if (!msg && popType=="danjing") {
        layer.msg(jsText.requirementDescriptionCheck)
        return false
    } else {
        description = msg;
    }

    var formType = "";
    if (popType =="danjing") {
        formType = jsText.monocrystallineSilicon;
    } else if(popType == "qita") {
        formType = jsText.efficientTileAssembly;
    } else if(popType == "solu") {
        formType = jsText.smartPhotovoltaicEnergySolutions;
    }
    // var emailTwo = $("[data-"+ popType +"]").data(popType);
    var emailTwo = $("#emailTwo").val();
    $.ajax({
        url: localDomain + "/form/businessSubmit",
        data:{
            name:name,
            phone:tel,
            email: mail,
            company: cname,
            needs: need,
            type: type,
            visitMethod: contact,
            description: description,
            content: contSolu,
            formType: formType,
            emailTwo: emailTwo
        },
        type: "post",
        dataType: "json",
        success: function (res) {
            if (res.success) {
                //关闭并重置表单
                $(".businessPop").hide();
                resetFormFun()
                layer.msg(jsText.successfullySubmitted)
            }
        },
        error: function () {
            console.log("error");
        }
    });

})

//重置表单
function resetFormFun(){
    $(".businessPop .cont .item input[name='cname']").val("")
    $(".businessPop .cont .item input[name='name']").val("")
    $(".businessPop .cont .item input[name='tel']").val("")
    $(".businessPop .cont .item input[name='mail']").val("")
    $(".businessPop .cont .checkbox input[name='need']").attr('checked',false)
    $(".businessPop .cont .checkbox input[name='type']").attr('checked',false)
    $(".businessPop .cont .checkbox input[name='contact']").attr('checked',false)
    $(".businessPop .cont .qita .textarea").val("")
    $(".businessPop .cont .danjing .textarea").val("")
}
