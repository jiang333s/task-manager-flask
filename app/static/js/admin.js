function updateOverviewInfo() {
    // 创建模态框
    const modal = document.createElement('div');
    modal.className = 'modal fade';
    modal.id = 'updateOverviewModal';
    modal.setAttribute('tabindex', '-1');
    modal.setAttribute('role', 'dialog');
    modal.setAttribute('aria-labelledby', 'updateOverviewModalLabel');
    modal.setAttribute('aria-hidden', 'true');

    // 创建模态框内容
    const modalContent = document.createElement('div');
    modalContent.className = 'modal-dialog';
    modalContent.setAttribute('role', 'document');

    // 创建模态框内容部分
    const modalBody = document.createElement('div');
    modalBody.className = 'modal-content';

    // 创建模态框头部
    const modalHeader = document.createElement('div');
    modalHeader.className = 'modal-header';
    modalHeader.innerHTML = '<h5 class="modal-title" id="updateOverviewModalLabel">更新概览信息</h5>' +
        '<button type="button" class="close" data-dismiss="modal" aria-label="Close">' +
        '<span aria-hidden="true">&times;</span></button>';
    modalBody.appendChild(modalHeader);

    // 创建表单元素
    const updateForm = document.createElement('form');
    updateForm.className = 'modal-body';
    updateForm.id = 'updateOverviewForm';

    // 添加输入框
    const inputNames = [
        'province',
        'province_visits',
        'year_province',
        'city',
        'city_visits',
        'year_city',
        'total_revenue',
        'year_revenue',
        'total_visits',
        'year_data',
    ];
    // 定义每个输入框的提示信息
    const inputTooltips = {
        'province': '请输入省份',
        'province_visits': '请输入省份访问量',
        'year_province': '请输入年省份数据',
        'city': '请输入城市',
        'city_visits': '请输入城市访问量',
        'year_city': '请输入年城市数据',
        'total_revenue': '请输入总收入',
        'year_revenue': '请输入年收入数据',
        'total_visits': '请输入总访问量',
        'year_data': '请输入年数据',
    };

    for (const inputName of inputNames) {
        // 创建输入框
        const input = document.createElement('input');
        input.type = 'text';
        input.name = inputName;
        input.className = 'form-control';
        input.placeholder = inputTooltips[inputName];
        input.setAttribute('data-toggle', 'tooltip');
        input.setAttribute('data-placement', 'top');
        input.setAttribute('title', inputTooltips[inputName]);

        // 添加输入框
        updateForm.appendChild(input);
    }


    // 添加提交按钮
    const submitButton = document.createElement('button');
    submitButton.type = 'button';
    submitButton.className = 'btn btn-primary';
    submitButton.textContent = '提交';
    submitButton.onclick = submitUpdateForm;
    updateForm.appendChild(submitButton);

    modalBody.appendChild(updateForm);
    modalContent.appendChild(modalBody);
    modal.appendChild(modalContent);

    // 将模态框添加到页面
    document.body.appendChild(modal);

    // 使用Bootstrap的JS组件激活模态框
    $(modal).modal('show');

    // 启用Tooltip
    $('[data-toggle="tooltip"]').tooltip();
    $(modal).modal('show');
}

function submitUpdateForm() {
    // 获取表单数据
    const formData = {};
    const form = document.getElementById('updateOverviewForm');
    const inputs = form.getElementsByTagName('input');
    for (const input of inputs) {
        formData[input.name] = input.value;
    }

    // 检查是否所有输入都已填写
    if (Object.values(formData).every(value => value.trim() !== '')) {
        // 进行提交处理
        fetch('/admin/update_overview', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData),
        })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    // 更新成功，同时更新时间
                    updateLastUpdateTime();
                    // 移除模态框
                    const modal = document.getElementById('updateOverviewModal');
                    $(modal).modal('hide'); // 隐藏模态框
                    modal.remove();
                } else {
                    alert('更新失败：' + data.message);
                }
            })
            .catch(error => {
                console.error('Error:', error);
                alert('更新失败：' + error.message);
            });
    } else {
        // 提示用户填写所有元素
        alert('请填写所有元素');
    }
}

