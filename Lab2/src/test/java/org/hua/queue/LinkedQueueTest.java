/**
 * This code is part of the lab exercises for the Data Structures course at Harokopio
 * University of Athens, Dept. of Informatics and Telematics.
 */
package org.hua.queue;

import static org.junit.Assert.*;

import org.hua.queue.LinkedQueue;
import org.hua.queue.Queue;
import org.junit.Test;

public class LinkedQueueTest {

	@Test
	public void testLinkedQueue() {
		Queue<Integer> q = new LinkedQueue<>();
		
		assertTrue(q.isEmpty());

		int count = 100000;

		for (int i = 0; i < count; i++) {
			q.push(i);
			assertTrue(q.size() == i + 1);
			assertTrue(q.first() == 0);
		}

		int current = 0;
		while (!q.isEmpty()) {
			assertTrue(q.first() == current);
			assertTrue(q.pop() == current);
			current++;
		}
		assertTrue(q.isEmpty());
	}

}
