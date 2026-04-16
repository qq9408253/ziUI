def element_center(driver,element):
    """智能视窗定位（兼容动态布局）"""
    driver.execute_script(""" 
            const bufferZone = 100;  // 预留顶部导航栏高度 
            arguments[0].scrollIntoView({
                behavior: 'auto',    // 可选'smooth'实现动画滚动 
                block: 'center',
                inline: 'nearest'
            });
            window.scrollBy(0,  -bufferZone);  // 避开固定导航栏 
        """, element)
    return element
