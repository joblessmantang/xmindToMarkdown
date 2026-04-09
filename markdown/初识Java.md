---
title: "初识Java"
date: 2026-04-06 19:58:26
---


# 初识Java


## 计算机发展史

  - **机器语言**
  - **汇编语言**
  - **高级语言**
    - **java**

## Java发展简史

  - **作者：詹姆斯·高斯林**
    - 
![c35fb703](images/c35fb703_871dde40.png)

  - **出品公司sun公司**
    - **美玉SUN公全称SUN Microsystems,田t坦
福大学研究生于1982年创建，名称源于Stanford
University Network**
  - **发明原因**
    - **要求：因为不同的厂商选择不同的CPU和操作系统，因此要求该语言不能和特定的体系结构绑在一起，所以要求：语言本身是中立的，也就是跨平台。**
  - **发展史**
    - 
![46a0b367](images/46a0b367_2da21615.png)

  - **java各版本含义**
    - **J2EE**
      - **Java2 Enterprise Edition,定位在服务器端的应用。**
    - **J2SE (JAVASE)**
      - **Java2 Standard Edition,定位在个人计算机上的应用。**
    - **J2ME (JAVAME)**
      - **Java2 Micro Edition,定位在消费性电子产品的应用上。**
  - **java特性**
    - **跨平台**
    - **简单**
    - **安全**
    - **面向对象**
      - **封装**
      - **继承**
      - **多态**
      - **抽象（可选**
    - **健壮**

## 配置环境变量

  - **将系统变量加一个JAVA_HOME变量，值为安装路径，然后再环境变量里面加入%JAVA_HOME%/bin**
  - **成功识别Java关键字**
  - 
![9c6dc811](images/9c6dc811_325b0cd8.png)


## dos系统

  - **切换盘符**
    - **c:  d:**
  - **目录操作**
    - **cd change directory改变当前文件夹**
    - **dir directory查看当前目录下的文件和子文件**
    - **cd.返回上一级目录**
    - **Cd\返回根目录**
    - **make directoryt创建当前文件夹**
    - **rd remove directory删除当前文件夹**
    - **copy复制文件**
    - **del delete删除文件**
    - **exit退出命令窗口**
    - **cls clear screenj清除屏幕**
    - **tab键命令自动补齐，帮助自动完成，文件名或者文件夹**
    - **上下箭头键显示之前或者之后己执行过的命令**

## 第一个Java程序

  - **新建文件夹以及一个txt文件，使用记事本打开输入代码，然后更改后缀名。**
    - 
![45eca3c9](images/45eca3c9_cad3cede.png)

  - **通过javac Hunan.java编译得到字节码Hunan.class，然后执行java Hunan就可以执行**
    - **java11+的新特性，能够直接执行java Hunan.java**
      - **临时编译

直接运行

不走 classpath 查找机制**