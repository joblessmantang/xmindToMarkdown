---
title: "IO流"
date: 2026-04-06 19:58:26
---


# IO流


## 集合补充

  - **collection是集合类的上级接口，继承与他的接口主要有set和list
collections是针对集合类的一个帮助类，他提供一系列静态方法实现对各种集合的搜索，排序，线程安全化等操作**

## 概念

  - **java.io包也是java内置的包，其中包含一系列列对文件和目录的属性进行操作，对文件进行读写操作的类；**
  - **流的概念**
    - **是指一连串流动的数据信号，是以先进先出的方式发送和接收数据的通道**

## 分类

  - **按流的方向分类**
    - **输入流：数据流向是数据源到程序
（InputStream，Reader结尾的流**
    - **输出流：数据流是程序到目的地
OutputStream，Writer结尾的流**
  - **按处理的数据单元分类**
    - **字节流：按照字节读取数据(InputStream,OutputStream,Writer结尾的流**
    - **字符流：按照字符读取数据（Reader，Writer），命名上以Reader/Writer结尾的流一般是字符流**
  - **按处理对象不同分类**
    - **节点流（普通流）：可以直接从数据源或目的地读写数据。**
    - **处理流（包装流）：不直接连接到数据源或目的
地，是“处理流的流”。通过对其他流进行封装，目的地主要是简化操作和提高程序的性能**
  - 
![605f7e99](images/605f7e99_add1cb0d.png)


## 字节流

  - **FileInputStream**
    - **构造方法**
      - 
![bbb058a9](images/bbb058a9_a2f5470b.png)

    - **常用方法**
      - 
![fa110b30](images/fa110b30_4e1d9fea.png)

    - **示例代码**
      - 
![6e9abbfa](images/6e9abbfa_78665a15.png)

      - 
![9603cceb](images/9603cceb_1b649f76.png)

    - **字节输入流**
  - **FileOutputStream**
    - **构造方法**
      - 
![88cd262a](images/88cd262a_737a820b.png)

    - **常用方法**
      - 
![08bc32de](images/08bc32de_ad00730e.png)

    - **示例代码**
      - 
![d3f55575](images/d3f55575_c00c292d.png)

      - 
![53b77c79](images/53b77c79_82713d92.png)

    - **文件复制**
      - 
![d22a3471](images/d22a3471_b006e71a.png)

    - **字节输出流**

## FileReader类

  - **FileReader类**
    - **字符输入流**
      - **构造方法**
        - 
![97d5cc62](images/97d5cc62_dbc20614.png)

      - **该类从文件中逐个地读取字符，效率比较低下，因此一般将该类对象包装到缓冲流中进行操作**
  - **FileWriter类**
    - **字符输入流**
      - **构造方法**
        - 
![22e5b746](images/22e5b746_2a98846a.png)

  - **配合缓冲流使用**

## 缓冲流

  - **字符缓冲流**
    - **BufferedReader类**
      - **构造器**
        - 
![f7051751](images/f7051751_555751cc.png)

      - **常用方法**
        - 
![c1a38b70](images/c1a38b70_2f34b44f.png)

      - **示例代码**
        - 
![0e204a86](images/0e204a86_237959d0.png)

    - **BufferedWriter类**
      - **构造器**
        - 
![7c04e4a7](images/7c04e4a7_fca3ab64.png)

      - **常用方法**
        - 
![1e202a57](images/1e202a57_6a82030a.png)

      - **示例代码**
        - 
![5a570ffa](images/5a570ffa_d30e11df.png)

  - **使用装饰器模式**
  - **字节缓冲流**
    - **BufferedOutputStream类**
      - **构造器**
        - 
![39d858e0](images/39d858e0_f7dac936.png)

      - **代码**
        - 
![4290d0b2](images/4290d0b2_d9414a30.png)

      - **flush方法：实现刷新缓冲区，将数据写入文件**
    - **BufferedInputStream类**
      - **构造器**
        - 
![49d8a9c5](images/49d8a9c5_c88ad14b.png)

  - **缓冲流的优势**
    - **可以使用缓冲流进行文件读取操作，缓冲流是一个包装流，目的是缓冲作用，加快读取和写入数据的速度**

## 对象流

  - **ObjectOutputStream**
    - **对象输出流**
  - **ObjectInputStream**
    - **对象输入流**
  - **将对象化序列化后进行输出输入操作**
  - **序列化操作**
    - **把java对象转换为字节序列的过程成为对象的序列化，把字节序列恢复为java对象的过程称为对象的反序列化**
  - **序列化的作用**
    - **1，把对象的字节序列永久地保存到硬盘上，同尺寸放在一个文件中，也就是执行持久化操作**
    - **2.在网络上传送对象的字节序列。比如：服务器之间的数据通信，对象传递。**
  - **序列化代码**
    - 
![0f2d0aa0](images/0f2d0aa0_9013ecda.png)

      - 
![5735f418](images/5735f418_3b3533b4.png)

  - **反序列化代码**
    - 
![0f2e372b](images/0f2e372b_bfe3e10c.png)
