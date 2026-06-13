(function(){
// $(function(){
// 	$(".conditionTab1 span").click(function(){
// 		if (!$(this).hasClass("on")) {
// 			var ind=$(this).index()
// 			$(this).addClass("on").siblings().removeClass("on")
// 			$(".screenSwiper .swiperItem").eq(ind).show()
// 			$(".screenSwiper .swiperItem").eq(ind).siblings().hide()

// 			$(".conditionTab2").eq(ind).show()
// 			$(".conditionTab2").eq(ind).siblings().hide()
// 			$(".conditionTab2").eq(ind).find("span").removeClass("on")
// 			$(".conditionTab2").eq(ind).find("span").eq(0).addClass("on")

// 			$(".conditionTable").each(function(){
// 				$(this).find(".tableItem").eq(ind).show()
// 				$(this).find(".tableItem").eq(ind).siblings().hide()
// 				$(this).find(".tableItem").eq(ind).addClass("on")
// 				$(this).find(".tableItem").eq(ind).siblings().removeClass("on")
// 				$(this).find(".tableItem.on table").eq(0).show().siblings().hide()
// 			})
// 			screenSwiperFun();
// 		}
// 	})

// 	$(".conditionTab2 span").click(function(){
// 		if (!$(this).hasClass("on")) {
// 			var ind=$(this).index()
// 			$(this).addClass("on").siblings().removeClass("on")
// 			$(".conditionTable").each(function(){
// 				$(this).find(".tableItem.on table").eq(ind).show()
// 				$(this).find(".tableItem.on table").eq(ind).siblings().hide()
// 			})
// 		}
// 	})
// 	$(".conditionTab1 span").eq(0).click()
// 	$(".conditionWrap").mCustomScrollbar()
// })


$(function () {
	$(".aboutPage .section4 .itemBox .item").on("mouseover click", function () {
		$(this).addClass("on").siblings().removeClass("on")
	})

	$(".aboutPage .section4 .itemBox .item").eq(0).click();


	
})

function screenSwiperFun(){
	var screenSwiper= new Swiper('.screenSwiper .swiperItem .swiper-container', {
		slidesPerView:1,
	    spaceBetween:0,
	    autoplay:10000,
	    speed:600,
		loop:true,		
	    nextButton: '.screenSwiper .swiper-button-next',
	    prevButton: '.screenSwiper .swiper-button-prev',
		navigation: {
			nextEl: '.screenSwiper .swiper-button-next',
			prevEl: '.screenSwiper .swiper-button-prev',
		  },
    });

    //screenSwiper.update()
}
  document.onkeydown = function () {
            if (window.event && window.event.keyCode == 123) {
                event.keyCode = 0;
                event.returnValue = false;
            }
        }
          document.onkeydown = function () {
        if (event.ctrlKey && window.event.keyCode == 83) {
            return false;
        }
    }
$(function(){
	var tabSwiper = new Swiper('.section1 .tabs .swiper-container', {
		slidesPerView:5,   
		paginationClickable: true,
		breakpoints: {
		 
			1024: {  
				slidesPerView:5
			},
			640: {  
				 
				slidesPerView:2
			}
		}
		 
	});
	$(".talentPage .section1 .tabs .swiper-slide").click(function(){
		if (!$(this).hasClass("on")) {
			var ind=$(this).index()
			$(this).addClass("on").siblings().removeClass("on");
			$(".talentPage .section1 .contItem").eq(ind).show().siblings().hide();
		}
	})
	 
	 
	// tabSwiper code removed



	console.log('长',$('.foothrefbox .ies').find('a').length)
	if($('.foothrefbox .ies').find('a').length == 1) {
	$('.foothrefbox .ies').css({
		'padding-top':'0',
		'left':'0',
		'width': '100%'
	})
	}

	 
})

let tishi = ``
        const successFun = function(tsy) {
            tishi = ``
            tishi = `
            <div class="tanchubox">
                <div class="tanchu success">
                    <p>${tsy !== undefined ? tsy : ""}</p>
                    <div class="close1"></div>
					<div class="tanchuicon">
                    	<img src="/images/success1.png" alt="">
					</div>
                </div>
            </div>
            `
            $('body').append(tishi)
            $('.tanchubox').show()
            $(".success").fadeIn()
            $('.close1').click(function () {
            $('.tanchubox').hide()
            $('.tanchu').hide()
            location.reload();
        })
        }

        const failFun = function(tsy) {
    
            tishi = ''
            tishi = `
            <div class="tanchubox">
                <div class="tanchu fail">
                    <p>${tsy}</p>
                    <div class="close1"></div>
                    <img src="/images/fail1.png" alt="">
                </div>
            </div>
            `
            $('body').append(tishi)
            $('.tanchubox').show()
            $(".fail").fadeIn()        
            $('.close1').click(function () {
                console.log(123);
                $('.tanchubox').hide()
                $('.tanchu').hide()
            })
        }
})();
