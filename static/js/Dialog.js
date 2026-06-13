function Dialog(){
	this.init = function(opt){
		this.desTitle = opt.title;
		this.src = opt.src;
		var _this = this;
		var mask = $('.videoMask');
		//生成mask
		this.mask = $(' <div class="videoMask"></div>');
		//生成dialog
		this.dialog = $('<div class="videoDialog">');
		//生成close
		this.close = $('<span class="close"></span>');
		//生成video父元素
		this.videoInner = $('<div class="videoInner">');
		//生成video元素
		this.video = $('<video controls="" autoplay="" name="media" id="videoId"><source src="" type="video/mp4"></video>')
		//生成dis 
		this.des = $('<p class="des">');
		
		if(mask.length<=0){
			this.createHtml();
		}
		this.close.on('click',function(){
			_this.closeDialog();
		})
	}
}
Dialog.prototype.createHtml = function(){
	
	this.des.html(this.desTitle);
	this.video.attr('src',this.src);
	this.video.get(0).play();
	this.videoInner.append(this.video).append(this.des);
	this.dialog.append(this.close).append(this.videoInner);
	$('body').append(this.mask).append(this.dialog);
	this.pos();
	
	
}
Dialog.prototype.pos = function(){
	//var st = document.documentElement.scrollTop||document.body.scrollTop;
	var ht = this.dialog.outerHeight();
	var winh = $(window).height();
	var top = (winh-ht)/2;
	this.dialog.css({'top':top});
	 
}
Dialog.prototype.closeDialog = function(){
	this.mask.remove();
	this.dialog.remove();
}
jQuery(function(){
	$('.videoList .videotc').on('click',function(e){
		var _this = this;
		e.preventDefault();
		var dg = new Dialog();
		dg.init({
			title:$(_this).data('title'),
			src:$(_this).data('video')
		})
	});
	
	
	
});
