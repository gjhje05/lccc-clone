function loadComponent(id, url) {
    return new Promise((resolve, reject) => {
        const container = document.getElementById(id);
        if (!container) {
            reject(new Error(`容器 ${id} 未找到`));
            return;
        }
        
        fetch(url)
            .then(response => {
                if (!response.ok) {
                    throw new Error(`HTTP错误! 状态: ${response.status}`);
                }
                return response.text();
            })
            .then(html => {
                container.innerHTML = html;
                resolve();
            })
            .catch(error => {
                console.error(`加载组件 ${url} 失败:`, error);
                container.innerHTML = `<div class="error">加载组件失败，请检查网络连接</div>`;
                reject(error);
            });
    });
}


// 初始化页面
document.addEventListener('DOMContentLoaded', function() {
    // 加载头部和尾部
    Promise.all([
        loadComponent('header11', 'static/components/header.html'),
        loadComponent('pnl_xuanfu', 'static/components/footer.html'),
        loadComponent('mhead', 'static/components/sjfooter.html'),
    ])
    .then(() => {
        console.log('所有组件加载完成');
        highlightCurrentPage();
    })
    .catch(error => {
        console.error('组件加载失败:', error);
    });
    
    // 初始化其他功能
    initPage();
});