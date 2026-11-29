---
title: "Blog 1"
date: 2026-09-29
weight: 1
chapter: false
pre: "<b>3.1. </b>"
---

# QUEUES ARE NOT JUST FOR ASYNCHRONOUS PROCESSING – THEY ALSO TEACH SYSTEMS HOW TO WAIT

Previously, whenever I thought about Message Queues, I immediately associated them with a mechanism for handling asynchronous tasks.

For example, sending emails, delivering notifications, processing background jobs, or synchronizing data between services.

However, after reading the article *Using SQS to Throttle Writes to DynamoDB*, I gained another perspective: a Queue can also be used as a tool to control the pressure placed on different components within a system.

## The Problem Is Not the Number of Requests, but the Difference in Processing Speeds

Imagine a system with two components:

- **Producer:** Receives requests and generates data that needs to be written.
- **Consumer:** Retrieves data and writes it to the database.

What happens if the Producer can generate 10,000 messages per second, while the Consumer can only process 1,000 messages per second?

Without an intermediate mechanism, the Producer may send more work than the database can handle.

However, when SQS is placed between them, the situation can be handled differently.

The Producer continues sending messages to the Queue. Meanwhile, the Consumer retrieves messages at a rate that matches its processing capacity.

Messages that have not yet been processed remain in the Queue and wait for their turn.

This sounds quite simple, but it can significantly change the way we design systems.

## Accepting Slower Processing in Exchange for Stability

In the article, the author presents an example of an e-commerce system using DynamoDB with Provisioned Capacity.

When the number of orders suddenly increases, DynamoDB may not be able to handle the write throughput coming from Lambda functions.

One possible solution is to switch to On-demand Capacity, but this can result in significantly higher costs.

Another approach is to use SQS to regulate the write rate.

I particularly like the second approach because it does not try to solve every problem simply by increasing resources.

Instead, the system is designed to understand the limitations of each component and adjust how they work together.

This is an important principle in system architecture: we cannot expect every component to process requests at the same speed.

## But a Queue Is Not Magic

There is something I think we should not overlook: when switching to asynchronous processing, we also accept certain trade-offs.

**First, latency.**

Previously, users might receive results immediately after a request was processed. However, when a Queue is introduced, they may only receive a notification that their order has been accepted and will be processed later.

**Second, duplicate message processing.**

With Standard Queues, SQS provides at-least-once delivery, meaning a message may be delivered more than once.

Therefore, consumers need to be designed to be idempotent to prevent the same order from being recorded or processed multiple times.

**Third, backlog monitoring.**

If messages consistently arrive faster than they can be processed, the Queue will continue to grow.

At that point, we are not actually solving the problem; we are simply delaying it.

That is why monitoring the number of messages waiting in the Queue, message waiting time, and the Consumer's processing capacity is so important.

## What I Learned

After reading this article, I no longer see a Queue only as a tool for running background jobs.

It can also act as an intermediate layer that allows services to operate more independently, reduces their dependence on each other's processing speeds, and helps the system handle unexpected traffic more effectively.

I think that when designing a system, instead of only asking:

*"How can we process more requests?"*

We should also ask:

*"What happens if one component cannot process requests as quickly as the others?"*

Perhaps this is one of the most important questions to consider when building a system that can handle varying workloads reliably.

## Reference

Using SQS to Throttle Writes to DynamoDB:  
https://hackernoon.com/using-sqs-to-throttle-writes-to-dynamodb


link post:https://www.facebook.com/groups/awsstudygroupfcj/posts/2352892478809044/?notif_id=1795934844838074&notif_t=group_post_approved&ref=notif
