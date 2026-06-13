$(function() {
    var teams = new Swiper('.teams', {
        slidesPerView: 4,
        loop: true,
        autoplay: true,
        pagination: {
            el: '.swiper-pagination-teams',
            clickable: true,
        },
        breakpoints: {
            320: {
                slidesPerView: 2,
                spaceBetween:20,
            },
            751: {
                slidesPerView: 4,
            }
        }
    })


    var hzs = new Swiper(".hzs", {
        loop: true,
        slidesPerView: 5,
        autoplay: true,
        spaceBetween: 25,
        // slidesPerGroup: 5,
        pagination: {
            el: '.swiper-pagination-hzs',
            clickable: true,
        },
    });

    var mbhzs = new Swiper(".mbhzs", {
        loop: true,
        autoplay: true,
        pagination: {
            el: '.swiper-pagination-mbhz',
            clickable: true,
        },
    });


    var honors = new Swiper('.honors', {
        loop: true,
        slidesPerView: 4,
        spaceBetween: 30,
        autoplay: true,

        pagination: {
            el: '.swiper-pagination-honors',
            clickable: true,
        },
    })

    var mbhonors = new Swiper(".mbhonors", {
        loop: true,
        autoplay: true,
        pagination: {
            el: '.swiper-pagination-mbhonors',
            clickable: true,
        },
    });

    var swiper = new Swiper(".dsjcen .myyratswiper", {
        autoplay:true,
    breakpoints: {
320:{
slidesPerView: 1,
  spaceBetween: 10,
},
750:{
    spaceBetween: 10,
slidesPerView: 4,
}
},
    spaceBetween: 30,
    navigation: {
        nextEl: '.swiper-button-next',
        prevEl: '.swiper-button-prev',
    },
});



})