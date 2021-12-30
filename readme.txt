This is data classify and tag project by django.
Add api to query data by django-rest-framework,please use postman access api
api:http://127.0.0.1:8000/getdata

++++git tips++++
工作区-->暂存区-->版本库

0.初始化
git init 文件夹名
git status # 查看git管理文件夹的状态


1.提交到暂存区
1.1. git add .  #提交当前文件夹里所有文件到暂存区
1.2. git commit -m 'add query data api'  #把暂存区的文件提交到版本库

2.分支操作
2.1. 查看分支
git branch
2.2. 创建分支 
git branch dev
2.3. 切换分支（master,dev,...）
git checkout master #切换到master分支
2.4. 删除分支
git branch -d dev #不当删除当前分支，需要切换到其他分支然后删除
2.5. 合并分支
git merge dev #当前分支master，将dev合并到master

3.提交代码push
git remote
git remote add origin https://gitee.com/js2thon/dsm.git
git push origin master



4.回退到版本库某个版本
git log #查看历史版本
git reset --hard  版本号


5.拉取其他开源代码
git clone https://gitee.com/xxx/xxx
